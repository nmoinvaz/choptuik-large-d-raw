# I1111-macm3-s2: stage 2's k_c 127 test, R2 against chord035, root without the near-solution ladder (#1111 stage 2)

Machine: macm3 (MacBook Air M3, 8 threads, 24 GB), runner t5-macm3 on the account claude-me (terminal t1v; the claude-me2 terminal t1t is retired). Written 2026-11-28 17:18 UTC, before the runs.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1111, comments 7242335580 (commands and bars), 7242601177 and 7242762300 (method; k_c 55 result: K35 and chord-all 6.6e-10 apart where det M had 3.4e-3). Order: the coordinator's hc task (2026-11-28 17:17 UTC).
Git over SSH and gh do not work on this Mac: code and raw by anonymous HTTPS, nothing pushed, no gh; the coordinator pushes and posts from the bundle and the post files.

Code: new worktree ~/Source/choptuik-1111s2 at 8cdfa90b (wip/i1111-stage2; its tip 604c7ee8 changes the docstring only; ell_orth.py git blob 2003c4e0), from solver/matter.
Venv ~/Source/venv-macm3-1058b (numpy 2.5.4, scipy 1.18.1, ellrs neon accelerate).
Inputs (raw main c7b18a13b, blobs checked with git hash-object --no-filters): R2 = I1101-dh170/in/sol_l1kc127k035w2_D23.0000.npy (25ba3a91) with l1kc127k035w2.jsonl (9111bfca; 8351 steps);
chord035 = I1110-macm3/sol_chord035_D23.0000.npy (205b6a90) with sol_chord035_D23.0000.map.json (3bed6d4d; R0's state re-solved on R2's 8351-step map).
Block cache (about 0.4 GB each, kept local, outside the raw clone): ~/Source/I1111s2-local/c127.

## Commands (from solver/matter; OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=2 ELL_ORTH_B12_THREADS=2, nice 10, caffeinate -is, detached, cap 18000 s each via common/capped_run.py; run_job.sh)
0. python3 ell_orth.py selftest (exit 0 first), and with --mutate=keepall, cutplus, lref (each exit 1)
1. python3 ell_orth.py root R2REC R2NPY 23.0 0.095 0.150 r2_orth.jsonl --interp=0.094:0.151:9 --b12=rust --floors=3e-5,1e-5,1e-4,1e-6,0 --lrefs=lo,0.1225,hi --tol=1e-10 --cache=LOCALDIR/c127 --tag=r2 --pin=25ba3a91,9111bfca > r2_orth.log
2. python3 ell_orth.py root CH035MAP CH035NPY 23.0 0.095 0.150 ch035_orth.jsonl --interp=0.094:0.151:9 --b12=rust --floors=3e-5,1e-5,1e-4,1e-6,0 --lrefs=lo,0.1225,hi --tol=1e-10 --cache=LOCALDIR/c127 --tag=ch035 --pin=205b6a90,3bed6d4d > ch035_orth.log
The two root jobs run at once (4 threads of the budget 6). Estimate from the issue: about 2.3 h per job on macm3.

## Bars (#1111 stage 2's, comment 7242335580, written before the runs)
1. The interpolation check is <= 1e-12 at every block, or the job refuses (exit 3); then rerun with --interp=0.094:0.151:13.
2. |root(R2) - root(chord035)| <= 1e-5 at floor 3e-5, lambda_ref lo.
3. Control: floor 0 (det M) differs by more than 1e-5, or gives nosign.
4. Each root record carries rho_max at the cut (rho_at_cut) and one past it (rho_next): if floor 3e-5 does not sit in a gap at k_c 127 (rho_next < 1e-3 or rho_at_cut > 1e-6), report it:
   a finding, not a reason to move the floor.
   AMENDED 2026-11-28 18:09 UTC (t5's hc, before any k_c 127 gap number existed: no root record, no 'rho_max at the cut' line in either log): the absolute test above is replaced by
   a clean gap = rho_next / rho_at_cut >= 100 with floor 3e-5 between them (k_c 55's accepted gap, 1.09e-6 and 7.73e-4, fails the absolute test narrowly; its ratio is 710). Report both numbers and the ratio.
5. A floor that gives nosign is rerun over a sub-bracket inside [0.094, 0.151] (the cache makes it cheap).
Bar 5's rerun (added 2026-11-28 19:12 UTC, after the full-bracket results; the order gives no sub-bracket, and the two ends had the same sign at those floors): run_sub.sh tiles (0.095, 0.150) in 22 sub-brackets of 0.0025, one `ell_orth.py root` each (same --interp, --cache, --tag, --pin, --b12, --tol),
floors 3e-5, 1e-5, 1e-4 and 0 (control: det M's roots must show up in the sub-brackets that hold them), lambda_ref the numbers 0.095, 0.1225, 0.15 (as in the full-bracket run, so P is the same). No change to ell_orth.py.
   3. run_sub.sh r2_sub R2REC R2NPY r2 25ba3a91,9111bfca       4. run_sub.sh ch035_sub CH035MAP CH035NPY ch035 205b6a90,3bed6d4d      (two at once, 1 BLAS thread each; ~30 s per sub-bracket)
Reading: lambda_ref lo and hi are the references; 0.1225 may lie near a root (R2's det M root is 0.117825, chord035's 0.127591).

## Log
- 2026-11-28 17:18 UTC: README written before the runs; selftest exit 0 (PASS, 0.5 s) and the three mutations exit 1 (selftest*.log), 17:17-17:19 UTC.
- 2026-11-28 18:09 UTC t5's gap-test correction (hc 18:09 UTC) recorded above in bar 4 and in make_post_s2.py (selftest: the k_c 55 gap and a ratio-50 case planted; passes). At the time the jobs were computing blocks (655 s per node, 9 nodes); no root record existed.
- 2026-11-28 19:11 UTC: r2_orth and ch035_orth ended, both exit 4 (the nosign roots count as not reaching tol), 1 h 53 min each after 10 block computations (about 650-710 s each, 6717 s for R2). Bar 1: the interpolation check passed in both (largest 5.7e-15 and 4.9e-15 against 1e-12, `interpolated - direct` line in each log).
  Full bracket (0.095, 0.150): floors 3e-5, 1e-5, 1e-4 are nosign at every lambda_ref in both states (2 evaluations, the same sign at both ends); floor 1e-6 and floor 0 reached tol.
- 2026-11-28 19:12-19:24 UTC: bar 5 reruns r2_sub, ch035_sub (run_sub.sh above): 22 sub-brackets each, all exit 4 (a nosign root), exit files 4. At floors 3e-5, 1e-5 and 1e-4 f has one sign at all 23 grid points (0.095 to 0.150 by 0.0025) at every lambda_ref in both states: no root. At floor 0 each (state, lambda_ref) has exactly one sign change, at det M's root.

