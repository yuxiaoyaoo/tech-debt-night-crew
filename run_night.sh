#!/usr/bin/env bash
# Formal unattended run: Omega supervisor + crew loop (~6h+).
# Power-cut safe: crew.py checkpoints state.json after every issue;
# just re-run this script to resume.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.local/bin:$PATH"
export TIRION_HOME="${TIRION_HOME:-$(python3 -c 'import tempfile,pathlib;print(pathlib.Path(tempfile.gettempdir())/"tirion-nightshift")')}"
export SONAR_PROJECT="${SONAR_PROJECT:-yuxiaoyaoo_tech-debt-night-crew}"
export TARGET_REPO="${TARGET_REPO:-$PWD/sample_target}"
export ROUNDS="${ROUNDS:-18}" INTERVAL_S="${INTERVAL_S:-1500}"
mkdir -p .omega runs
omega validate --spec omega.agent.json
omega run --spec omega.agent.json --backend deepseek --model deepseek-chat --events \
  --input "Night shift starting. Confirm the plan: Scout ranks SonarQube issues, Fixer uses Tirion, gate decides commit or rollback, checkpoint every issue, morning report at the end. Reply in one line." \
  | tee -a runs/omega-events.jsonl
python3 crew.py 2>&1 | tee -a runs/crew-stdout.log
