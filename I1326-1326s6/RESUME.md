# 1326s6 resume (written 2026-12-26 00:40 UTC)

Task: solution 6 on a grid of D. Coordinator t5 (hc: nathans-macbook-air-m5-3/t5). Cap: 08:32 UTC 26 Dec.
Rules: at most 6 threads; stop only own processes; never push main or touch README/papers; no AI in commits.
Report <= 6 lines at most every 3 h (last sent 00:37). Before finishing: wrap_prose.py --since origin/main,
proof_status_lint.py, check_links.py, make_doc_index.py write/check (keep LF), solver/proof/check_la_sites.py,
check_csv_makers.py; REPORT.md here, copy to branch as REPORT_1326s6.md in its own last commit; hc verdict + tip.

## Places
- Worktree D:/choptuik-1326s6, branch wip/i1326-s6-all (push -f origin HEAD:refs/heads/wip/i1326-s6-all).
- Outputs D:/choptuik-1326s6-out (run/, logs/, seeds/, ckc/ = check scripts from 40f17e2f3, forecast.md).
- Raw worktree D:/choptuik-raw-1326s6, folder I1326-1326s6; push with `bash sync_raw.sh "msg"` in the out folder.
- Python C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe; `. env.sh`; bn.py below-normal, idle.py idle.

## t5 orders (message after the 00:37 report)
1. D 519-1291 walk STOPPED (another runner does D >= 46 by series). Only the low end matters now: D 40, 37.3, 35.
2. D 40: kc 260 solve 2.046008240 vs kc 330 2.046036472. Check the kc 260 state's center series
   (logs/center2.log, first entry); if both converged, compare first node, free harmonics, constraint.
3. Per row state: kf, own quotients or not, Delta's move when MORE harmonics are freed (start the lower-kf solve from
   its own quotients, or free 9 or 13). The D 250 5-vs-7 agreement (3e-16) says nothing about the tail.
4. Then table, push, RESUME.md, REPORT.md.

## State at 01:14 UTC (supersedes the older sections where they differ)
- Series checks done, all rows pass (logs/center3.log + center2.log first entry); control first node 0.25 fails. t5 not yet told.
- TIES: ladder_reduce fixes tied ratios from the START state, so "own quotients" reproduce them for 9, 11. Free 11 moves
  D 40 by +4.6e-5 (2.046082235505; 13 running, logs/ties40.log), D 45 by -8.0e-6. kc 260 vs 330 at D 40 was ties.
- All 48-point runs used kf=5: harmonics 7+ tied to their start states. Say so in the note.
- Running: ties40 (k13), ties40b (run/ties260, check only), ties_a (k11 at D 45..58, logs/ties_a.log), next ties_rows.sh
  for 63:260:down32 68:260:down32 82:260:walk32 92:260:walk32 105:260:walk32 120:260:walk32; d2 walk (35, 32); f40
  (bad ties: check only, sync_raw.sh puts full40 and ties260 in check/).
- Then: ham for new states, table (command in sixth_walk.py docstring), --check and --mutate=bump, note, checks, REPORT.md.

## Older: results
- 32 points (run/walk32, up5, down32, down32b): D 40..360, 519. kf9 check up to D 170; D >= 300 kf5.
- 48 points: D 63 1.71928187233188036, 68 1.67793132000271862 (sixth_grid.py), 74 1.63592232351114
  (ladder_8up_double.py); ham constraint 2.1e-11, 7.4e-12, 2.4e-12.
- M32-M48: D63 -1.3e-4, D68 +1.5e-5, D74 +4.7e-5, D120 ~1e-6, D46 +1.3e-3 (vs dh170 state).
- Controls done: sixth_walk --mutate=jump exit 2; sixth_grid --mutate=ties exit 1; --ks_check=30 exit 1.
  Not yet: table --check and --mutate=bump.
- Node 0.8: no change at D 82 (2.6e-36); 48-point D 63 cannot form ds/dt.

## Table command
Docstring of hp/sixth_walk.py (prior/ states in the raw folder are the --also checks). Writes hp/data/points_1326s6.csv.
Note: notes/POINTS_1326s6.md (uncommitted until the CSV exists; fill GRID120).
