# I1177-win2/below216: predicted stage times of each step, written before its run (the log is read at twice each)

## Step 1, D 206.0 (degree 2, KMAX 23, 4 threads, win2 beside D 100000 at BelowNormal)

Basis: mm5's P3 at 4 threads (guess + jump 13 s, ks gate + h5-h11 759 s, h13 428 s, tail h13 to h23 at M 48 3594 s, k* 549 s, total 5343 s = 89 min), grown by 1 + 0.0063 (216.13 − 206) = 1.064, times win2's factor 1.0 to 1.15
(win2 at 3 threads ran 90 to 99 min at D 253 to 260 against mm5's 4 threads 91.8 beside other jobs; the factor at 4 threads is unmeasured). The sentinel `watch_below216.sh` wakes at twice each figure.

| stage | predicted | 2x limit |
|---|---|---|
| guess + jump | 15 s (step 0's guess and jump took 16 s) | 60 s (the watcher's floor) |
| ks gate + h5 to h11 (rls) | 14 min | 28 min |
| h13 at M 32 (rls13) | 8.5 min | 17 min |
| tail h13 to h23 at M 48 | 66 min | 130 min |
| k* stage | 10.5 min | 22 min |
| whole job | 100 min (95 to 110) | 200 min |

Guess distance: −2.93e-8 (the model), stop if the recorded guess is off the converged jump by more than 2.9e-7 or the jump does not converge. B1 |direct − C| ≤ E = 1.0187938315024635e-17, C 1.693616144903736113642057552040350077554,
predicted share of E 0.076 to 0.078 (|direct − C| 7.8e-19 to 8.0e-19); B2, B3 as in `../step3/plan_below216.md` section 5. c23 model 7.1e-26 (cap 1e-25 not reached: KMAX 23).
Sources (M 32 h13 states): P3 `release_ls_h13_D216.1312.npz` (blob 3dd11cbb), P2 `..._D228.1312.npz` (c49818ae), P1 `..._D245.6366.npz` (364bdd67).
