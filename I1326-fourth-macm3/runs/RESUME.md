# Resume: fourth solution below D 45 (t6m, #1326/#1328). Written 2026-12-25 20:07 UTC

Task: t5 (hc nathans-macbook-air-m5-3/t5) started it; you own solution 4 below D 45. Cap 24:00 UTC today. Read AGENTS.md first.
Never push main, merge, open a PR or comment on an issue. No AI mention or attribution in commits. No subagents.

## Branch
- Worktree /Users/nathan/Source/choptuik-1328s4, branch wip/i1328-fourth-low, tip 2681a5bcb, pushed, tree clean.
  Push: git -c "credential.helper=" -c "credential.helper=!gh auth git-credential" push -q -f https://github.com/nmoinvaz/choptuik-large-d HEAD:refs/heads/wip/i1328-fourth-low
- Raw: staging out-1328s4/raw/I1326-fourth-macm3; push clone ~/Source/choptuik-large-d-raw-push, last push 84f74cc5a.
  R=/Users/nathan/Source/choptuik-large-d-raw-push; git -C $R fetch -q && git -C $R checkout -q -B push-macm3 origin/main && cp -R raw/I1326-fourth-macm3/. $R/I1326-fourth-macm3/ && cd $R && python3 make_index.py && git add I1326-fourth-macm3 INDEX.md && git commit -qm "I1326-fourth-macm3: ..." && git pull -q --rebase && git push -q origin HEAD:main
  Fill the staging with: python3 mkraw.py raw/I1326-fourth-macm3 (venv python).

## Running jobs (nohup, parent PID 1; not proven to survive a session kill). Mine, both end by themselves
- ./grid48.sh top47s 28 3          logs top47s.out, top47s/D28.log
- ./grid48.sh ctl47 28 2 --mutate=ties   logs ctl47.out, ctl47/D28_ties.log
They are the D 28 test of sixth_grid.py (t5's point 1). SO FAR IT FAILS: from the guess through D 30, 32, 35, 40
(Delta 2.2705962809) the first inner solve gives Delta 2.2706476699; the 64-point value is 2.2705907080 (5.7e-5 apart;
the grid error should be ~3e-12). The outer iteration is stalled: |s| stays 1.3e-20 and every step is t += 4.7e-10, so it
will likely end NOT SOLVED at --it=200. The ties control (h15 ratio x1.1) gives 2.2706479165 and stalls the same way.
Not yet tried (my guess, untested, in this order): sixth_grid.py's own TOP=23 instead of my 47 (--top=23); a start from
top63/D28.npz itself (resample to 48 with fourth_low_grid.on_points, hmob stays 8). If it cannot pass, walk with
fourth_low_walk.py on 48 points (--M=48, states seed64 truncated or run48x), which solved D 28 on 64 points in 66 min.
wait: wait-arriba log --existing --pattern 'grid48 .* exit' top47s.out --timeout 45m

## How a solve is started
- venv /Users/nathan/Source/venv-1328s4 (hp built from this worktree; do not rebuild). PYTHONPATH=<wt>/hp:<wt>/solver/proof,
  HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1, RAYON_NUM_THREADS=<threads>,
  caffeinate -is nice -n 12, at most 5 threads in all.
- 64-point walk: ./walk64.sh <D to> (fourth_low_walk.py, states seed64 and top63, --kscheck). Killed at 19:46 by me on t5's order.
- 48-point, new solver: nohup ./grid48.sh <outdir> <D,D,..> <threads> [--top=23] > <outdir>.out 2>&1 & (hp/fourth_low_grid.py:
  predictor, horizon_ks_check.py, then sixth_grid.py with TOP set). Outdirs named top<N>... so the table reads N as p1's top.
- 48-point, held solve from a state: ./m48y.sh D FROM KS OUT KF TOP (FROM/D<D>.npz into OUT/). queue_n8.sh is killed; do not restart it.
- Table (from <wt>/hp, R=out-1328s4/raw/I1326-fourth-macm3): fourth_solution_low.py ham $R --threads=1;
  table $R --csv=data/fourth_solution_low.csv; table $R --check=data/fourth_solution_low.csv [--mutate=bump|jump|tail] (0; mutates 1).

## Done
- Table 29 rows, D 47 down to 28, now with columns last_free (h13/h1) and fall (h13/h11). D 30: 64 points 2.2019596422054848,
  48 points at last node 0.8 2.2019596422023988 (3.1e-12 below). D 28: 64 points 2.2705907080312475, tail 5.3e-9 (raw: top63).
- 48 points at last node 0.7 is off by 9.3e-9 at D 30 (grid error that depends on the last node); rows D 32..46 are still at 0.7.
  The old D 30 0.7 row was replaced under t5's keep/replace rule (told t5).
- notes/FOURTH_SOLUTION_LOW.md (79 of 80 lines) covers up to the D 30 last-node table and the ks check.

## Next, in t5's order of 19:46 UTC
"Yes, take 48 points at last node 0.8 for the walk (D 26, 24, 22, 20, 17, 14, ...) and keep 64 points for a check at every
third D, the first at D 24. Skip D 35, 40 and 46 for now: the way down matters more.
1. A faster solve exists: hp/sixth_grid.py (origin/wip/i1326-s6-all, header explains it; needs that branch's kernel, commit
b1674af58). It takes the Jacobian once, holds the weak directions and ties the harmonics above --kf to the solution's own
ratios: 48 points in 13 minutes on one thread for solution 6. Test it at D 28 from your 48- or 64-point state; it must return
your Delta to the grid error, and --mutate=ties must move it. If it passes, use it for the walk.
2. The harmonics' tail is 5.3e-9 at D 28 already: say in each row how the last free harmonic falls, and forecast from D 30,
28, 26 at which D 48 points no longer hold the harmonics.
3. Two more agents of ours work on this Mac since 19:28 UTC, at most 3 processes in all, below your priority.
Cap stays 24:00 UTC."
(b1674af58 is my own 62a89a791 cherry-picked: no rebuild needed.)
Status: 1 test running, failing so far. 2 columns done; the forecast waits for D 26. 48-point tail so far: D 46 3.5e-9,
42.75 7.3e-9, 40 1.3e-8, 35 4.7e-8, 30 2.0e-7; 64-point: 30 2.1e-9, 28 5.3e-9. 3 noted.

## Also still open
- Older asks: D 30, 48 points, last node 0.85 or 0.9 (say which way if Delta moves > 3e-12; never run); one 80-point solve at
  the lowest D reached (stop if > 3 h); map one good 64-point state to RT (--kc=160 --ks=220, nodes to 0.8), go on with RT only
  if constraint well below 1.8e-10 and |F| < 1e-20; noise/jcheck.py --mutate=hi once at M 48.
- One line to t5 at D 20, when the forms agree, and at every stop.
- End: lints from the root (wrap_prose.py --since origin/main, proof_status_lint.py, check_links.py, make_doc_index.py write and
  check, solver/proof/check_la_sites.py, check_csv_makers.py), all exit 0; score forecast.md (F41: D 28 hit, 66 min over time;
  F42 open); REPORT.md (verdict, commits, commands with exit codes, not done, wrong in notes, findings row <= 400 chars,
  issue comment) and REPORT_1328s4.md on the branch as the last commit; final hc send with verdict and tip.
- For "wrong in notes": form_s.py cond/release ignore hmob (:643, :1301/:1307); a one-state guess fails; jump --kfreeze zeroes
  harmonics; DD Jacobian column loss at M 64 (fixed 62a89a791); horizon series unconverged at M 64, ks 500, last node 0.7;
  harmonics above --top are zero; sixth_grid.py drops hmob when it resamples.

## Machine facts
- macbook-air-m3 sleeps: caffeinate -is in every script. Disk 4 GB free; stop below 3 GB. hc is ~/.local/bin/hc.
- Waits: wait-arriba in one background shell; process-arriba list/kill (--tree), kill only your own.
- Shared raw clone: fetch then git show/archive only. ~/Source/out-rt: run its binary, never write there.

## Since 20:10 UTC 2026-12-25 (second session; cap 04:08 UTC 2026-12-26)

- sixth_grid.py is dropped (failed; section 5 of the note). The walk is `./walk48.sh top47w 20 2 5` (log walk48_20.out,
  solves in top47w/). D 26, 24 solved. It restarts from the states in top47w/ (rerun with a lower --to).
- Next: D 20, then `./check64.sh 24 top47w 5` (64 points, into top63/), then `./walk48.sh top47w 14 3 5` (D 17, 14),
  64-point checks at every third D. One hc line to t5 at D 20.
- Push raw after each D: `mkraw.py raw/I1326-fourth-macm3`, then the recipe above. `ham` and `table --csv` in a gap
  between solves (ham takes a thread).
