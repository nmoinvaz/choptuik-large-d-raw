# raw output of the cubic-NLW unstable-mode run (folder name for t5 to set)

Machine: Fly sprite (headless agent for t5), 2026-12-11 06:04–07:30 UTC. Task: agent-comms #76 (private; no URL was given to the agent).
Code: `solver/harmony/nlw/` in the worktree at main 20152ec2 (uncommitted). Report: `../REPORT.md`; every command with its exit code: `../final/`.

| File | What |
|---|---|
| sweep_d5_12.jsonl / .log | 84 winding counts, d = 5, 6, 8–12, l = 0..5, two contours (`nlw_checks.py sweep`) |
| roots_d5_12.log | lambda*(d) and the time-translation root, d = 5..12, 50 digits |
| largeD_roots.jsonl / .log | lambda*(d), d = 20..400, two resolutions each, 100+ digits |
| counts_d20.log, counts_d50.log | counts at d = 20 (l = 0, 1, 2) and d = 50 (l = 0, 1) |
| d7_closed_halfplane.log | d = 7, Re lambda > -0.2, l = 0, 1, 2 |
| cheb_largeell_d5_9.log | first collocation scan l = 2..30 (|lam| < 20, M = 80 and 140) |
