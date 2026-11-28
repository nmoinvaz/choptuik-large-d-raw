# I1111-macm3: the mode determinant in double-double at k_c 127, D 23.0, two states and a control (#1111 stage 1)

Machine: macm3 (MacBook Air M3, 8 threads, 24 GB), runner t5-macm3, account claude-me2. Written 2026-11-28 09:44 UTC, before the runs.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1111 (stage 1; its k_c 55 result is comment 7231937181). Order: the coordinator's hc task (2026-11-28 09:43 UTC).
Git over SSH and gh do not work on this Mac: code and raw by anonymous HTTPS, nothing pushed, no gh; the coordinator pushes and posts from the bundle and the post files.

Code: worktree ~/Source/choptuik-ell1fast at 693a4d79, from solver/matter (ell_ddm.py is unchanged since the issue's pin 49664990). Venv ~/Source/venv-macm3-1058b (Python 3.14.3, numpy 2.5.4, scipy 1.18.1).
Raw main 71eefc7bf. States (blobs checked with git hash-object --no-filters): R2 = I1101-dh170/in/sol_l1kc127k035w2_D23.0000.npy (25ba3a91; record l1kc127k035w2.jsonl 9111bfca: 8351 steps, |F| 3.1242e-10),
chord035 = I1110-macm3/sol_chord035_D23.0000.npy (205b6a90; R0's state re-solved on R2's kappa 0.35 map, 8351 steps, |F| 3.1190e-10).

## Commands (three at once, 2 threads each: OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2, nice 10, caffeinate -is, 28800 s cap each, from solver/matter; run_ddet.sh NAME STATE OUT [--mutate=hionly])
1. python ell_ddm.py det R2NPY 23.0 127 0.122 --kappa 0.35 --out ddet_r2.jsonl
2. python ell_ddm.py det CHORD035NPY 23.0 127 0.122 --kappa 0.35 --out ddet_chord.jsonl
3. python ell_ddm.py det R2NPY 23.0 127 0.122 --kappa 0.35 --out ddet_r2_hionly.jsonl --mutate=hionly   (the control)
(`det` rebuilds each system from its state alone: DSSEll with Delta_ref = z[-1], freeze_from(z, kappa); it prints the RK4 step count first.)

## Bars (the order's, written before the runs)
1. Each run prints 8351 RK4 steps (else stop that run and report) and its five LU variants agree in sign.
2. The control: hionly's ln|det| differs from ddet_r2's by more than hionly's own five-variant spread (else double-double adds nothing here).
3. Report the two states' dd ln|det| difference and signs at lambda 0.122 (between the two roots, 0.11782 and 0.12759), beside the hybrid's for both
   (d18_secant's records at the nearest lambda, or one hybrid evaluation each at lambda 0.122 with --b12=rust).
Reading: the dd difference near the hybrid's -> the operator's sensitivity, as at k_c 55 (0.812 for 2e-10); the dd signs equal and the hybrid's differ -> float64 blocks 0-11 cause part of it.
Expect hours (all 13 blocks in double-double, about 8300 unknowns); the first run's build time is reported when it prints.

## Log
- 2026-11-28 09:44 UTC: README written before the runs.
- 2026-11-28 09:44:15 UTC the three dd runs started (run_ddet.sh via common/launch_1070.py; ddet_*.out, ddet_*.jsonl, ddet_*.exit); each printed "kappa 0.35: 8351 RK4 steps".
- 2026-11-28 14:12:25 UTC first dd results printed: dd M build 14383 s (r2) and 14380 s (chord), 5 LU about 349 s each; r2 signs -1 x5, ln|det| -4223.666900610501 (spread 5.5e-12); chord signs +1 x5, ln|det| -4225.486937170010 (spread 1.3e-11); hionly still in its LUs.
- 2026-11-28 14:13 UTC t5 (14:13 UTC) approved the hybrid evaluations at 0.122 as planned (chord035 with R2's stub is fine: same map, |F| within 1e-2): run_hyb.sh = d18_secant.py scan STUB STATE 23.0 0.122 hyb_NAME.jsonl --b12=rust --b12_threads=2
  (R2: its stub, --pin=25ba3a91,9111bfca; chord035: R2's stub l1kc127k035w2.jsonl, --pin=205b6a90,9111bfca), 2 Rust threads each, started by start_hyb.sh when ddet_r2.exit and ddet_chord.exit exist (so the budget of 6 threads holds).
- 2026-11-28 14:41:42-14:45:02 UTC the three dd runs ended, all exit 0 (ddet_chord 14:41:42, ddet_r2 14:42:12, ddet_r2_hionly 14:45:02); the hybrid evaluations started 14:42:15 UTC (hyb_r2.out, hyb_chord.out).
  Bar 1: 8351 steps in each run, five LU signs agree in each. Bar 2 (hionly 4.80 from ddet_r2 against its own spread 0.44): fires; hionly's sign stays -1 (at k_c 55 it flipped).
- 2026-11-28 14:45 UTC reading rule for bar 3, written before the hybrid results are read: "near" = the hybrid's ln|det| difference of the two states within 10% of the dd difference (the k_c 55 stage 1's bar 4 used 10%); signs: dd equal and hybrid different -> float64 blocks 0-11 cause part;
  dd signs different and hybrid signs equal to dd's, difference near -> the operator's sensitivity. Anything else is reported as is.
- 2026-11-28 14:42:15-14:56:35 UTC the two hybrid evaluations at lambda 0.122 ended, exit 0 (hyb_r2.out/.jsonl, hyb_chord.out/.jsonl; 851 and 861 s wall, two at once, 2 Rust threads each): R2 hybrid -1, ln|det| -4223.664002000728 (dln 4.3e-5, robust);
  chord035 hybrid +1, ln|det| -4225.488694046307 (dln 1.7e-4, robust). Hybrid difference -1.824692 against the dd -1.820037: 0.26% apart (rule: near = within 10%), signs as dd's: the operator's sensitivity, as at k_c 55.
  The fast float64 matrix of the scan has chord035's sign -1 (ln|det| -4215.44), DSSEll.mode_matrix's float64 +1 (-4215.52); the hybrid and dd are +1.
- 2026-11-28 14:57 UTC post_1111.md built by make_post_1111.py (--selftest passes, --mutate=tol fails).
