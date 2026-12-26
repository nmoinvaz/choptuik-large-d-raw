# 1326s6 resume (written 2026-12-26 00:55 UTC)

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

## t5 orders (00:45 message)
1. D 519-1291 walk STOPPED (another runner does D >= 46 by series). Only the low end matters now: D 40, 37.3, 35.
2. D 40: kc 260 solve 2.046008240 vs kc 330 2.046036472. Check the kc 260 state's center series
   (logs/center2.log, first entry); if both converged, compare first node, free harmonics, constraint.
3. Per row state: kf, own quotients or not, Delta's move when MORE harmonics are freed (start the lower-kf solve from
   its own quotients, or free 9 or 13). The D 250 5-vs-7 agreement (3e-16) says nothing about the tail.
4. Then table, push, RESUME.md, REPORT.md.

## Running at write time (background tasks)
- down32b walk (d2.sh, logs/d2.log): D 46, 40 done; 35 failed from far guess; 37.32 in progress, then 35, 32.
- D 120 on 48 points (f120.sh, logs/f120.log): 1.4557170126119, next step 4.7e-8, nearly solved.
- D 40 on 48 points (f40.sh, logs/f40.log, kc 330, 1 thread).
- series checks (ckc/run2.sh, logs/center2.log).

## Results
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
