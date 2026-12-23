# Tech Debt Night Crew (Night Shift hackathon)

Demo (2:50): https://www.loom.com/share/efa972aeddd24481bbead7119d901d73

An Omega-supervised two-agent night crew that pays down tech debt while
you sleep — and proves it in the morning.

**Scout** (Omega agent, `omega.agent.json`, DeepSeek) ranks open
SonarQube issues by severity × fixability and picks the next fix.
**Fixer** hands it to Tirion headless (`tirion --prompt`, DeepSeek,
reasoning off; escalate only on repeated failure). The change is
committed **only if tests pass and the SonarQube quality gate is not
ERROR**; otherwise it is rolled back and the reason recorded. This is
the "Best" collaboration tier: Omega decides, Tirion edits, SonarQube
gates every merge.

## Architecture

    SonarQube Cloud API ──► Scout (Omega run, per round)
    (public project,              │ picks 1 issue
     tokenless read)              ▼
                            Fixer ──► tirion --prompt (headless edit)
                                      │
                                      ▼
                            tests + quality gate ──► commit / rollback
                                      │
                            state.json checkpoint (atomic, every issue)
                                      │
                            runs/*.jsonl + morning report

- **Power-cut safe**: checkpoint after every issue; kill/restart
  resumes without redoing finished work. Proven for real on the
  formal night run: three mid-night interruptions, three resumes
  from `state.json`, zero finished issues redone.
- **Unattended**: formal run 2026-12-22 22:00:44 CST →
  2026-12-23 04:11:50 CST (6h 11m, `runs/night-crew.jsonl`):
  **18/18 issues fixed and committed, 0 rollbacks, 0 needs-human**,
  tests 23/23 green after, Sonar gate OK before and after,
  total DeepSeek cost ≈ $0.03. 12 fixes recorded gate=OK; 6 recorded
  gate=UNKNOWN when the SonarCloud API timed out mid-round — the log
  says so instead of hiding it.
- **Honest morning report**: fixed / rolled-back / needs-human, with
  gate status — no silent failures.
- **Sample target**: `sample_target/` is a small legacy shop codebase
  (billing/inventory/users/reports, 23 tests) carrying ~18 real
  fixable smells, so a full night has a real queue. The same loop
  runs against any repo via `TARGET_REPO`.

## Run

    export PATH="$HOME/.local/bin:$PATH"
    ./run_night.sh        # Omega kickoff + 18-round unattended loop
    DRY_RUN=1 python3 crew.py   # no model calls, sample queue with SONAR=0

SonarQube project: `yuxiaoyaoo_tech-debt-night-crew` (public;
issues/gate/measures readable via API without a token — verified
2026-12-17). Set `SONAR_TOKEN` only for private projects.
`run_night.sh` stages the persistent `~/.tirion-nightshift` profile
into a private `/tmp` dir each start (Tirion refuses group-writable
parents) and relinks the workspace if the volume identity changed.

## Demo plan (≤3 min)

1. Kickoff: `run_night.sh`, Omega event stream + Scout's first pick.
2. One full round live: Tirion edit → tests → gate → commit.
3. Power-cut: kill mid-run, restart, show resume skipping done work.
4. Morning report + SonarQube dashboard before/after.
5. The 6h run log (`runs/`) as unattended evidence.
