# Night Shift submission packet (numbers filled from the real night run)

Deadline: 2026-12-24 02:29 CST.
Repo: https://github.com/yuxiaoyaoo/tech-debt-night-crew
SonarQube: project yuxiaoyaoo_tech-debt-night-crew (public)

## Night run evidence (2026-12-22 night, runs/night-crew.jsonl)
- [x] Run start/end: 2026-12-22 22:00:44 CST -> 2026-12-23 04:11:50 CST
      (6h 11m log span; crew_done processed=18). The run survived three
      mid-night interruptions (worker/session restarts at ~00:27, ~01:01
      and ~03:03 CST) and resumed from state.json each time without
      redoing finished issues — the power-cut resume path, exercised
      for real, all in the same log.
- [x] Issues fixed / rolled back / needs-human: 18 / 0 / 0
      (all 18 sample-queue issues committed; 12 with gate=OK recorded,
      6 with gate=UNKNOWN because the SonarCloud API timed out during
      those rounds — recorded honestly in the log, not hidden)
- [x] Sonar quality gate before -> after: OK -> OK
      (re-verified via API after the run, 2026-12-23 04:13 CST)
- [x] Morning report: runs/morning-report-20261222.md
- [x] Omega events log: runs/omega-events.jsonl (42 lines)
- [x] Total DeepSeek cost: $0.028 for the night's Tirion fixes
      (20 tirion_done records incl. interrupted attempts; ~$0.0014/fix)
- [x] Tests after run: sample_target 23/23 green

## Project description (paste-ready)
Tech Debt Night Crew pays down tech debt while you sleep — and proves it
in the morning. An Omega-supervised Scout agent ranks open SonarQube
issues by severity x fixability; a Fixer hands each pick to Tirion
headless; the change is committed only if tests pass and the SonarQube
quality gate is not ERROR, otherwise it is rolled back with the reason
recorded. State is checkpointed after every issue, so a power cut
mid-night resumes without redoing finished work. The morning report
lists fixed / rolled-back / needs-human honestly — no silent failures.

## Demo (<=3 min) shot list
1. Kickoff: run_night.sh, Omega event stream + Scout's first pick. (0:00-0:30)
2. One full round: Tirion edit -> tests -> gate -> commit. (0:30-1:30)
3. Power-cut: kill mid-run, restart, resume skips done work. (1:30-2:15)
4. Morning report + Sonar dashboard before/after + 6h log. (2:15-3:00)

## X post draft (keyboard bonus entry; user approved posting if prize is worth it)
Built a night crew for tech debt at the @WeMakeDevs Night Shift 🌙

Omega's Scout ranks SonarQube issues → Tirion fixes them → quality gate decides commit or rollback. Ran unattended 6h11m overnight: 18 fixed, 0 rolled back, morning report at dawn. Checkpointed, so a power cut just resumes.

Repo: https://github.com/yuxiaoyaoo/tech-debt-night-crew
#NightShift #SonarQube

## LinkedIn post draft
For the WeMakeDevs Night Shift hackathon I built Tech Debt Night Crew — a two-agent system that pays down tech debt while you sleep, and proves it in the morning.

How it works: an Omega-supervised Scout ranks open SonarQube issues by severity × fixability; a Fixer hands each pick to Tirion headless; the change is committed only if tests pass and the SonarQube quality gate stays green — otherwise it's rolled back with the reason recorded. State is checkpointed after every issue, so a power cut mid-night resumes without redoing finished work.

The formal run: 6h11m unattended, 18 issues fixed, 0 rolled back, 0 flagged for humans, total model cost $0.03.

Repo: https://github.com/yuxiaoyaoo/tech-debt-night-crew

#NightShift #WeMakeDevs #SonarQube #AIAgents

## Pre-submit checklist
- [x] Final code + runs/ logs pushed to GitHub (browser upload,
      ee3b2af 2026-12-23 09:41 CST; local git has no credentials)
- [x] README numbers match the actual night run
- [ ] Demo video <= 3:00 (demo.mp4 made, 2:50, 1280x720, local),
      link uploaded + works logged-out
- [ ] X + LinkedIn posts live, URLs pasted into submission form
- [ ] Omega repo starred (Apple HomeView draw, user said they would star)
- [ ] Submit before 2026-12-24 02:29 CST; screenshot confirmation
