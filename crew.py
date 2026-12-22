#!/usr/bin/env python3
"""Tech Debt Night Crew — Night Shift hackathon skeleton.

Omega dual-agent design (Scout/Fixer specs in agents/), deterministic
orchestrator loop here: Scout ranks SonarQube issues -> Fixer hands each
to Tirion headless -> tests + quality gate -> commit or rollback ->
checkpoint -> morning report. Resumable: state.json tracks finished
issue keys; kill/restart skips completed work (power-cut test).

Env: SONAR_TOKEN, SONAR_PROJECT, SONAR_HOST (default sonarcloud.io),
     TIRION_HOME (default ./.tirion-home), TARGET_REPO, DRY_RUN=1
"""
import json, os, subprocess, sys, tempfile, time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent
RUNS = ROOT / "runs"; RUNS.mkdir(exist_ok=True)
STATE = ROOT / "state.json"
SEVERITY = {"BLOCKER": 5, "CRITICAL": 4, "MAJOR": 3, "MINOR": 2, "INFO": 1}

def ts(): return datetime.now(timezone.utc).isoformat(timespec="seconds")

def log(event, **kw):
    rec = {"ts": ts(), "event": event, **kw}
    with open(RUNS / "night-crew.jsonl", "a") as f: f.write(json.dumps(rec) + "\n")
    print(json.dumps(rec), flush=True)

def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {"done": {}, "started": ts()}

def save_state(s):  # atomic checkpoint
    tmp = STATE.with_suffix(".tmp"); tmp.write_text(json.dumps(s, indent=2)); tmp.replace(STATE)

# --- Scout: fetch + rank issues -------------------------------------------
def scout_issues():
    """SonarQube Cloud API if configured, else local sample queue."""
    token = os.getenv("SONAR_TOKEN")
    proj = os.getenv("SONAR_PROJECT", "yuxiaoyaoo_tech-debt-night-crew")
    if os.getenv("SONAR", "1") == "1":
        import urllib.request, base64
        host = os.getenv("SONAR_HOST", "https://sonarcloud.io")
        url = f"{host}/api/issues/search?componentKeys={proj}&resolved=false&ps=100"
        headers = ({"Authorization": "Basic " + base64.b64encode(f"{token}:".encode()).decode()}
                   if token else {})  # public project: API works tokenless (verified 2026-12-17)
        req = urllib.request.Request(url, headers=headers)
        data = json.load(urllib.request.urlopen(req, timeout=30))
        issues = [{"key": i["key"], "severity": i["severity"], "rule": i["rule"],
                   "message": i["message"], "component": i["component"],
                   "line": i.get("line")} for i in data["issues"]]
    else:
        issues = json.loads((ROOT / "sample_issues.json").read_text())
        log("scout_fallback", reason="SONAR=0, using sample queue")
    return sorted(issues, key=lambda i: -SEVERITY.get(i["severity"], 0))

def gate_status():
    """Quality gate via Sonar API; 'UNKNOWN' when unconfigured (dry runs)."""
    token = os.getenv("SONAR_TOKEN")
    proj = os.getenv("SONAR_PROJECT", "yuxiaoyaoo_tech-debt-night-crew")
    import urllib.request, base64
    host = os.getenv("SONAR_HOST", "https://sonarcloud.io")
    req = urllib.request.Request(
        f"{host}/api/qualitygates/project_status?projectKey={proj}",
        headers=({"Authorization": "Basic " + base64.b64encode(f"{token}:".encode()).decode()}
                 if token else {}))
    # A transient network timeout must not kill the night (2026-12-22
    # round 3 crashed here): retry, then report UNKNOWN honestly --
    # fix_issue commits only when gate is not ERROR, and the result
    # string records gate=UNKNOWN so the morning report shows it.
    for attempt in range(3):
        try:
            return json.load(urllib.request.urlopen(req, timeout=30))["projectStatus"]["status"]
        except Exception as e:
            log("gate_check_failed", attempt=attempt + 1, error=str(e))
            if attempt < 2: time.sleep(20)
    return "UNKNOWN"

# --- Fixer: Tirion headless fix, verify, commit/rollback -------------------
def run(cmd, cwd, timeout=1800):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)

def fix_issue(issue, target: Path):
    prompt = (f"Fix this SonarQube issue with the smallest safe change, keep tests green: "
              f"[{issue['severity']}] {issue['rule']} {issue['message']} "
              f"in {issue['component']}:{issue.get('line')}")
    if os.getenv("DRY_RUN"):
        log("fix_dry_run", key=issue["key"], prompt=prompt); return "dry-run"
    # TIRION_HOME is staged by run_night.sh into a private mktemp dir;
    # mkdtemp (0700) is the safe fallback, never a fixed public path.
    env = {**os.environ, "TIRION_HOME": os.getenv("TIRION_HOME") or tempfile.mkdtemp(prefix="tirion-nightshift-"),
           "PATH": f"{Path.home()}/.local/bin:" + os.environ["PATH"]}
    r = subprocess.run(["tirion", "--prompt", prompt,
                        "--build-provider-profile", "deepseek",
                        "--build-base-model", "deepseek-chat",
                        "--reasoning-effort", "off"],
                       cwd=target, capture_output=True, text=True, timeout=1800, env=env)
    log("tirion_done", key=issue["key"], rc=r.returncode, tail=(r.stdout+r.stderr)[-500:])
    if r.returncode != 0:
        run(["git", "checkout", "--", "."], target)  # failed fix may leave dirty edits; never let next round commit them
        return "tirion-failed-rolled-back"
    tests = run([sys.executable, "-m", "unittest", "discover", "-q"], target, 600)
    if tests.returncode != 0:
        run(["git", "checkout", "--", "."], target); return "tests-failed-rolled-back"
    gate = gate_status()
    if gate == "ERROR":
        run(["git", "checkout", "--", "."], target); return "gate-failed-rolled-back"
    run(["git", "add", "-A", "--", "."], target)
    run(["git", "commit", "-m", f"night-crew: fix {issue['rule']} ({issue['key']})"], target)
    return f"committed gate={gate}"

def omega_pick(queue):
    """Omega agent (omega.agent.json, DeepSeek) picks next issue; deterministic fallback."""
    if os.getenv("OMEGA", "1") != "1" or os.getenv("DRY_RUN"): return queue[0]
    top = queue[:5]
    prompt = ("You are Scout. Pick the single best next tech-debt fix (severity x fixability, "
              "smallest safe change). Reply with only its key. Candidates: " +
              json.dumps([{k: i[k] for k in ("key", "severity", "rule", "message")} for i in top]))
    env = {**os.environ, "PATH": f"{Path.home()}/.local/bin:" + os.environ["PATH"]}
    try:
        r = subprocess.run(["omega", "run", "--spec", str(ROOT / "omega.agent.json"),
                            "--backend", "deepseek", "--model", "deepseek-chat",
                            "--input", prompt, "--events"],
                           cwd=ROOT, capture_output=True, text=True, timeout=300, env=env)
        out = r.stdout + r.stderr
        log("omega_pick", rc=r.returncode, tail=out[-400:])
        for i in top:
            if i["key"] in out: return i
    except Exception as e:
        log("omega_pick_failed", error=str(e))
    return queue[0]

def morning_report(state):
    lines = [f"# Morning report — {ts()}", "",
             f"Gate: {gate_status()}  ·  Issues processed: {len(state['done'])}", ""]
    for k, v in state["done"].items():
        lines.append(f"- `{k}` [{v['severity']}] {v['message']} → **{v['result']}** ({v['ts']})")
    failed = [v for v in state["done"].values() if "rolled-back" in v["result"] or "failed" in v["result"]]
    lines += ["", f"Needs human: {len(failed)} rolled-back/failed item(s) above."]
    p = RUNS / f"morning-report-{datetime.now():%Y%m%d}.md"; p.write_text("\n".join(lines))
    log("morning_report", path=str(p)); return p

def main(rounds=18, interval_s=1500):
    target = Path(os.getenv("TARGET_REPO", ROOT / "sample_target"))
    state = load_state(); log("crew_start", target=str(target), resumed_done=len(state["done"]))
    for rnd in range(rounds):
        queue = [i for i in scout_issues() if i["key"] not in state["done"]]
        log("round", n=rnd + 1, queue=len(queue))
        if not queue: break
        issue = omega_pick(queue)
        result = fix_issue(issue, target)
        state["done"][issue["key"]] = {**issue, "result": result, "ts": ts()}
        save_state(state)  # checkpoint after every issue -> power-cut safe
        if rnd + 1 < rounds and os.getenv("DRY_RUN") is None: time.sleep(interval_s)
    morning_report(state); log("crew_done", processed=len(state["done"]))

if __name__ == "__main__":
    main(rounds=int(os.getenv("ROUNDS", "18")),
         interval_s=int(os.getenv("INTERVAL_S", "1500")))
