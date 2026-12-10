# I1239-dh170/pr2b: x86 loop check of PR 2b (the f64g and f64hg steps refined by multisolver's gcr)

Machine: dh170-fedora (Linux x86-64, i7-7700, AVX2). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1239 ; PR #1247.
Task (t5, 18:07 UTC 10 Dec 2026): build 33e880646e7785418b233346aba630851f015a92 (wip/i1239-newton-loop-gcr, "newton_solve: refine the f64g and f64hg
steps with multisolver's gcr", on main 358415e3; multisolver 0.5.1) in worktree ~/Source/choptuik-1239c with a new uv venv ~/Source/venv-1239c, the
low-memory recipe (`build_1239c.sh`: LTO off, 16 codegen units, 6 jobs, nice 10). Then, from hp/, `loop_check.py --threads=8` (all 16 cases) and three
controls, each of which must exit 1: `--cases=f64g,f64gfar --mutate=jvp`, `--cases=dd4retry --mutate=ulp`, `--cases=stall --mutate=armijo` (`run_loop_check.sh`).
Earlier runs: I1239-dh170 (PR 1, comment 7580622953), I1239-dh170b (PR 2, comment 7582282335).

## Predictions, written before the build (18:08 UTC 10 Dec)
- build: 15 to 17 min wall, peak RSS of the largest process 8 to 9.5 GiB (the PR 2 build: 15:47, 8.6 GiB; this commit changes driver.py, hp's Rust model and the multisolver call only slightly), rc 0.
- the 12 earlier cases (delta, far, stall, calls, refuse, f64, f64h, f64floor, f64retry, dd4, retry, dd4retry): bit for bit, 90%.
- f64g, f64hg, f64gblock, f64gfar: sized pass (the same end, the same steps along the same path, products within one, Deltas within the bound), 85%. On the Mac all four gave dDelta 0; here the Python loop's BLAS sums its dots in another order, so a nonzero dDelta below the bound is a pass (my guess: zero or at most a few 1e-29 for f64g and f64hg, 60%; a different number of products by one in at least one case, 40%).
- overall exit 0 in about 30 min with 8 threads (PR 2's 12 cases took 26 min at 6 threads; four f64g cases add a few minutes each), 70%.
- controls: jvp, ulp and armijo each exit 1, 95% each.

## Note (18:10 UTC 10 Dec): the second task of t5's order (#1153, D 3.022 at M 384) is dropped by t5 after my premise check; no solver call was made. dh610's D 3.022 M 384 is already converged by the tol test (|F| 1.78e-13, tol 1e-12, dDelta -2.7e-8 against M 320), and a deeper call would not change that the change is above the 1e-8 resolution bound.

## RESULT (19:31 UTC 10 Dec)

Build (33e880646, low-memory recipe, 6 jobs, nice 10): 15:25.27 wall, peak RSS 7.99 GiB (8380580 kB), rc 0. Versions in versions.txt.
Full run `loop_check.py --threads=8`: 18:24:06 to 19:15:21 UTC (51 min), exit 0, "PASS: every case bit for bit, the f64g cases within their bound". Every path was reached (the run fails otherwise).

| case | steps | result | s |
|---|---|---|---|
| delta | 3 | bit for bit | 249 |
| far | 6 | bit for bit | 469 |
| stall | 5 | bit for bit | 326 |
| calls | 5 | bit for bit | 334 |
| refuse | 3 | bit for bit | 267 |
| f64 | 3 | bit for bit | 27 |
| f64h | 3 | bit for bit | 152 |
| f64floor | 8 | bit for bit | 336 |
| f64retry | 6 | bit for bit | 114 |
| dd4 | 6 | bit for bit | 36 |
| retry | 3 | bit for bit | 225 |
| dd4retry | 3 | bit for bit | 54 |
| f64g | 3/3 | products [3,3,3] both, dDelta 0 (bound 2.6e-26) | 29 |
| f64hg | 3/3 | products [3,3,3] both, dDelta 0 (bound 2.0e-26) | 156 |
| f64gblock | 3/3 | products [3,3,3] both, dDelta 0 (bound 2.3e-26) | 27 |
| f64gfar | 6/6 | products [3]*6 both, dDelta 0 (bound 2.7e-26) | 273 |

Controls (each must exit 1; all exit 1):

| control | cases | what fired | exit |
|---|---|---|---|
| `--mutate=jvp` on f64g, f64gfar | 2 | DIFFERS, products [3,3,3] vs [30,0,0] and [3]*6 vs [30,0,0,0,0,0] | 1 |
| `--mutate=ulp` on dd4retry | 1 | DIFFERS, zl 5121 of 5121 entries | 1 |
| `--mutate=armijo` on stall | 1 | DIFFERS, zl 5051 of 5121, lu_solve lo 5121 of 5121 | 1 |

Predictions against result:
- Build 15-17 min: hit (15:25). Peak RSS 8-9.5 GiB: just below (7.99).
- 12 earlier cases bit for bit: hit.
- Four sized cases pass: hit. dDelta zero or a few 1e-29: hit (all four exactly 0). Products differ by one in at least one case: miss (equal in all four).
- Exit 0 in about 30 min: exit hit, time missed (51 min; the 12 earlier cases alone took 2589 s at 8 threads).
- Each control exits 1: hit.

The RuntimeWarning "overflow encountered in square" at `hpkernel/driver.py:161` appears in loop_check.log, as in the PR 2 runs.
