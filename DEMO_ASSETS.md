# Demo 素材（≤3 分钟，数字全部来自 2026-12-22 夜跑实录）

真实数字（口播/字幕用，别改）：
- 夜跑 2026-12-22 22:00:44 CST → 2026-12-23 04:11:50 CST，6 小时 11 分
- 18/18 个问题修复并提交，0 回滚，0 needs-human
- 12 项 gate=OK；6 项 gate=UNKNOWN（SonarCloud API 当轮超时，日志如实记录）
- 测试 23/23 绿；Sonar 质量门跑前跑后均 OK（跑后 API 复核）
- DeepSeek 总成本约 $0.03（约 $0.0014/项）
- 中途被打断 3 次（00:27 / 01:01 / 03:03 CST），每次靠 state.json 续跑、已完成项不重做

分镜（录屏命令都在 ~/workspace/nightshift 下）：
1. 0:00-0:30 开场：`head -5 runs/night-crew.jsonl` 显示 22:00:44 crew_start
   + `cat omega.agent.json` 一闪而过；字幕：Omega Scout 排名、Tirion 修复、Sonar 门把关。
2. 0:30-1:30 一轮全流程：挑 SAMPLE-5（22:01 CST，bare except）：
   `git show 0ae1e39` 看 diff，日志里 omega_pick → tirion_done → committed gate=OK 三行。
3. 1:30-2:15 断电续跑（真实事件）：日志里三次 crew_start 的 resumed_done
   = 7 / 9 / 14，中间没有重复修复；字幕点明这是真中断不是演的。
4. 2:15-3:00 晨报收尾：`cat runs/morning-report-20261222.md`（18 项全 committed）、
   Sonar dashboard 质量门 OK、`tail -2 runs/night-crew.jsonl` 显示 04:11:50 crew_done
   processed=18；结尾字幕：6h11m、18/18、$0.03。

注意：demo 里不要跑 tests/test_crew.py（会往正式日志写 scout_fallback 行）；
要演测试绿用 `cd sample_target && python3 -m unittest discover -q`。
