# RESUME (t4b, solution 5 grid points, #1326) written 2026-12-25 ~00:00 UTC

Machine dh370-fedora. Worktree /home/nathan/Source/choptuik-1326s5up, branch wip/i1326-s5-up, tip 12afe0241 (pushed). No PR,
no issue comment, no label, no subagents. Python: /home/nathan/Source/venv-1326k/bin/python. Out dir: /home/nathan/Source/out-1326s5up.
Cap 2026-12-26 08:31 UTC. At most 4 processes, nice 14, one thread each.

## State
- Running units: s5up-w6 (D 74, kf 5,9,13, from its own 48-pt state), s5up-w7 (D 45, then 44, 42), tail unit s5up-tail3 -> all.out.
  Stopped by t5's order: D 63 (w5), D 250 (w9), D 120 (w3 failed), D 68 (w2), D 47 (w1, cap), D 46 repeat (w8).
- Per-worker folders w5..w9 hold D<D>.log, D<D>_h<k>.npz (+.jsonl), walk.jsonl; a failed D has D<D>.failed0* files.
  Start `./w.sh NAME D,D,...` (env STARTS=file of globs, EXTRA="--cap 40000"), via systemd-run --user.
- Stage values so far (48 pts, Delta): D 47 kf5 1.8876756010014, kf9 1.8876756059357 (w1/D47.failed0_h9.npz; kf 13 not run);
  D 46 stored 48-pt kf5 1.902511965877070586 (reproduced by pilot a, off 5.8e-19); D 74 kf5 1.6431440838718;
  D 45 kf5 about 1.9180522 (see w7/D45_h5.npz.jsonl), kf 9 running.
- Center/horizon check (hk/chk.sh STATE..., scratch worktree choptuik-1326s5up-chk holds t5's horizon_ks_check.py): D 46 and
  D 47 moved 0.0, first node 0.15, ks 500/650, kc 330/420, exit 0. Run it on D 45 and D 74 states when done.
- sixth_grid.py (worktree choptuik-1326s5up-s6grid) fails on solution 5: table in notes/POINTS_1326s5up.md (pushed).
- Last-node 0.8 test not done (t5: test it at 32 points first; at 48 points D 63 failed with gain 2e33 on solution 6).
  Checks of repeats need --shift=1e-4 above D 140 (none of mine are above 140).

## To do (t5's plan)
1. When D 74 and D 45 have kf 9 states: run hk/chk.sh on them; stop w6/w7 after (or after kf 13 if it is near done).
2. points table hp/data/points_1326s5up.csv by `fourth_solution_low.py points RAW --sol=5 --csv=... --refs=...` (rows are passed rows
   of RAW/s/<run>/walk.jsonl; D 47 has no passed row, add one by hand from its stage states or leave it out and say so);
   register the maker command for check_csv_makers.py; run --mutate=bump (exit code).
3. notes/POINTS_1326s5up.md (at most 40 lines; has draft). Lints: wrap_prose.py --since origin/main, proof_status_lint.py,
   check_links.py, make_doc_index.py check/write, check_la_sites.py, check_csv_makers.py.
4. Raw folder I1326-1326s5up in /home/nathan/Source/choptuik-large-d-raw (separate worktree, no pull in the shared clone): README
   first line `# I1326-1326s5up: ...`, machine, issue URL; s/<run>/ with states, logs, walk.jsonl; make_index.py; push.
5. REPORT.md in out-1326s5up (verdict first, commits, commands with exit codes, not done, notes errors, findings row <= 400
   chars, issue comment draft); copy to branch as REPORT_1326s5up.md in its own last commit; hc message to t5 with the four values.
6. Memory: write a handover memory file and a line in MEMORY.md.
7. Score forecast.md (time guess 20-60 min per point was wrong: 5 h; D 250 forecast section unscored, run stopped).
