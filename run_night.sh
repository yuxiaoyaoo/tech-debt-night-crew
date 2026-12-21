#!/usr/bin/env bash
# Formal unattended run: Omega supervisor + crew loop (~6h+).
# Power-cut safe: crew.py checkpoints state.json after every issue;
# just re-run this script to resume.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.local/bin:$PATH"
# Tirion refuses a home under ~ (group-writable parent; verified 2026-12-19
# rehearsal: every fix failed). Keep the persistent DeepSeek profile in
# ~/.tirion-nightshift and stage a private copy under /tmp each start.
if [[ -z "${TIRION_HOME:-}" ]]; then
  TIRION_HOME="$(mktemp -d /tmp/tirion-nightshift.XXXXXX)"  # private 0700 staging dir
  export TIRION_HOME
  if [[ -d "$HOME/.tirion-nightshift" ]]; then
    cp -r "$HOME/.tirion-nightshift/." "$TIRION_HOME/"
  fi
fi
# Scout uses the local 18-issue sample queue (SONAR=0); the quality gate
# still checks Sonar, so the gate must be OK before the formal run starts
# or crew.py rolls back every fix (gate-failed-rolled-back).
export SONAR="${SONAR:-0}"
export SONAR_PROJECT="${SONAR_PROJECT:-yuxiaoyaoo_tech-debt-night-crew}"
export TARGET_REPO="${TARGET_REPO:-$PWD/sample_target}"
export ROUNDS="${ROUNDS:-18}" INTERVAL_S="${INTERVAL_S:-1500}"
mkdir -p .omega runs
omega validate --spec omega.agent.json
omega run --spec omega.agent.json --backend deepseek --model deepseek-chat --events \
  --input "Night shift starting. Confirm the plan: Scout ranks SonarQube issues, Fixer uses Tirion, gate decides commit or rollback, checkpoint every issue, morning report at the end. Reply in one line." \
  | tee -a runs/omega-events.jsonl || echo "WARN: omega kickoff failed, crew loop still runs (omega_pick retries per round)"
python3 crew.py 2>&1 | tee -a runs/crew-stdout.log
