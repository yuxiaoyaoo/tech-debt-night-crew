# Tech Debt Night Crew (Night Shift hackathon)

Omega dual-agent night crew: **Scout** ranks open SonarQube issues,
**Fixer** hands each to Tirion headless (`tirion --prompt`, DeepSeek),
commits only when tests pass and the SonarQube quality gate is not
ERROR, otherwise rolls back and records why. Checkpoint after every
issue (`state.json`, atomic write) -> kill/restart resumes without
redoing finished work. Timestamped JSONL log in `runs/`, honest
morning report at the end.

## Run
    export PATH="$HOME/.local/bin:$PATH"
    export TIRION_HOME=/tmp/tirion-nightshift  # 0700; Tirion refuses group-writable parents (home/workspace), /tmp sticky-bit passes
    export SONAR_TOKEN=... SONAR_PROJECT=... TARGET_REPO=/path/to/repo
    python3 crew.py            # 18 rounds x 25 min ≈ 6h+ unattended
    DRY_RUN=1 python3 crew.py  # no model calls

Without SONAR_* it uses `sample_issues.json` against `sample_target/`.
