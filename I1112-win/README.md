# I1112-win: R2 re-solved by chord steps onto R0's map (iii) and onto its own map (iv), and their roots, l = 1, k_c 127, D 23.0 (#1112, the laptop's two cases; winb)

Written before the run, 2026-11-28 16:16:03 UTC (the time of the README-first push; later pushes keep it). Nothing of this order had been run when the order, the bars and the estimates below were written. Run beforehand, read-only: the pins, the selftests of the tools (the `.dry` files), the driver's fake-mode tests of its checks (`selftest_driver_dry_1112.txt`). Runner: the winb session (surface-laptop-4, Windows 11, i7-1185G7 4 cores / 8 threads, 32 GB); coordinator t5.

## Order (t5, quoted)

**t5's hc of 2026-11-28 16:11 UTC (the next task for winb):** "new task, #1112 (read its body; it is the record): cases (iii) and (iv). Your worktree choptuik-i1111 at 0ee1d95d, venv-md510 with its Rust ellrs, your kept svd_r2.npz in C:/Users/nathan/Source/I1111-local (R2's SVD), and R2's inputs; 4 threads, BelowNormal, WMI, raw folder I1112-win/, README first. From solver/matter, OPENBLAS_NUM_THREADS=4:
  python i1101_weakdir.py chord svd_r2.npz <R2 jsonl> <R2 npy> 23.0 kappa=0.7 sol_chordR2to07_D23.0000.npy     (iii)
  python i1101_weakdir.py chord svd_r2.npz <R2 jsonl> <R2 npy> 23.0 kappa=0.69 sol_chordR2to069_D23.0000.npy   (control for (iii): a count other than 4179)
  python i1101_weakdir.py chord svd_r2.npz <R2 jsonl> <R2 npy> 23.0 kappa=0.35 sol_selfR2_D23.0000.npy          (iv)
  python i1101_weakdir.py chord svd_r2.npz <R2 jsonl> <R2 npy> 23.0 kappa=0.34 sol_selfR2_034_D23.0000.npy      (control for (iv): a count other than 8351)
Bars 1-2 of #1112: (iii)'s map 4179 steps exactly and (iv)'s 8351 exactly, |F| <= 5e-10 each, and both controls give other counts; otherwise stop that case. Then the two roots one after the other (or at once at 2 threads each if the budget allows), OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=4 (or 2), cap 28800 s each:
  python i1101_weakdir.py root sol_chordR2to07_D23.0000.npy 0.040 0.052 root_iii.jsonl --tol=1e-6 --b12=rust --b12_threads=4
  python i1101_weakdir.py root sol_selfR2_D23.0000.npy 0.110 0.125 root_iv.jsonl --tol=1e-6 --b12=rust --b12_threads=4
(widen once by 2x if a bracket does not bracket). Report delta = root - 0.0455917 for (iii) and root - 0.117824909 for (iv), each with its robust bracket, and #1112's reading. Push raw; post files as before."

**#1112 (the record):** question: how large is the root scatter between converged k_c 127, D 23.0 states of one system, and where does it come from? A chord re-solve onto the state's own map changes nothing but the strong band's final iterations; if its root moves by 1e-3 or more, the strong band is not fixed at |F| about 3e-10 and the solver's own convergence is the source. A chord re-solve onto another state's map is a second instance of #1110 (a chord state on R2's 8351-step map has lambda_1 9.8e-3 above R2's own), at another kappa and from the other side. Cases: (i) self-control macm3, R0, kappa=0.7 on R0's own 4179 steps, delta = root - 0.0455917; (ii) second #1110, macm3, R0 onto kappa=0.5, R1's 5847 steps, delta = root - 0.09500769; **(iii) reverse #1110, the laptop, R2 (25ba3a91, svd_r2), kappa=0.7, R0's 4179 steps, delta = root - 0.0455917; (iv) self-control, the laptop, R2, kappa=0.35, R2's own 8351 steps, delta = root - 0.117824909.** Acceptance: (1) each chord state's `.map.json` has its target map's step count exactly and |F| <= 5e-10, otherwise stop that case; (2) a control map (kappa 0.01 off) gives another count, otherwise the count cannot tell maps apart; (3) reading: (iv) |delta| <= 1e-5: chord steps on one map are idempotent and the scatter is the map change's; |delta| >= 1e-3: the solver's strong-band convergence itself scatters the root; (iii) |delta| against #1110's 9.8e-3, and three or more such deltas give the scatter's size. Estimate in the issue: a root about 4 h on the laptop at 4 threads. Follow-on: #1111 stage 2's acceptance (two states' roots within 1e-5) is measured against these deltas.

Stop rules (t5's, as in my earlier lanes): a refusal (pins, selftests, a chord acceptance of its case), an exception, or a step over its cap stops that case and is reported; the other case runs on. The no-bracket case is not a stop: t5 ordered one widening by 2x.

## Registered before the run

**Bars (t5's, #1112's, and the checks I add):**

| step | bar |
|---|---|
| start | the worktree is `wip/i1101-weakdir` at 0ee1d95d; the solver files, my `ellrs` build, R2's state and record (25ba3a91, 9111bfca) and the kept SVD (blob 8d373dc5) equal their blobs (table below); `d18_secant.py` selftest 0 and its controls 1 1 1; `ell_b12rs.py` selftest 0 and its controls `--mutate=nolam`, `--mutate=harm` 1 1 |
| chord (t5's) | each of the four exits 0; (iii)'s `.map.json` has **4179** steps and (iv)'s **8351**, exactly, and |F| <= 5e-10; the control `kappa=0.69` gives a count other than 4179 and `kappa=0.34` one other than 8351 (else that case stops) |
| my extra on the chord | `coords` of each chord state in R2's own bands (`coords_iii.log`, `coords_iv.log`: |dz|, dDelta, band fractions), and |z_chord - z_R2|, for information |
| root (t5's) | `root` on each chord state as ordered (tol 1e-6, Rust block 12, 4 threads, `maxev` the tool's default 20), cap 28800 s each; exit 0 (tol) or 4 (maxev or a non-robust point: the bracket is valid, reported as printed); one widening by 2x about the centre if the ends have the same hybrid sign ((iii) 0.034 to 0.058, (iv) 0.1025 to 0.1325); exit 3 (not the saved system) or a kill at the cap is reported |
| the reading (t5's #1112 bars; t5 rules) | root = the det-linear root `lam_lin` of the final robust bracket; **(iv)** |delta| <= 1e-5 idempotent, |delta| >= 1e-3 the solver's convergence scatters the root, between: neither bar; **(iii)** delta against +9.8e-3 (macm3's chord035 from R0 on R2's map: +9.7664e-3) |

**My own estimates (not predictions of the order):**

- **Chords:** macm3's took 10 s each (6 threads); here a minute or so each (loading the 1.1 GB SVD, a few residuals of 4179 or 8351 steps, about 0.6 s each; `jac` took 4983 s for 8295 columns): **5 min for the four**.
- **Evaluations:** one hybrid evaluation on 4 threads at k_c 127 took 1677 to 1756 s at 8351 steps (#1111's `detparts`, nothing else running). At 4179 steps, about half: **880 s (700 to 1100 s)**; at 8351 steps **1700 s (1600 to 1900 s)**.
- **(iii) root:** the two ends and 5 to 10 interior evaluations (the k_c 143 secants took 4 to 7; tol 1e-6 may end non-robust, as macm3's 1110 root did after 7 evaluations at width 1.0e-3): **7 to 12 evaluations, about 8000 s (6000 to 11000 s)**, 2.2 h.
- **(iv) root:** 7 to 12 evaluations at 1700 s: **about 15000 s (12000 to 20000 s)**, 4.2 h; under the cap of 28800 s unless it needs more than about 16 evaluations.
- **The whole run:** about **7 h** (5.5 to 9.5 h): the (iii) root at about +2.4 h, the (iv) root at about +6.7 h. The caps add up to 61200 s. I run the roots one after the other at 4 threads: two processes at 2 threads each would take about 1.5 times the time per evaluation each (the scan at k_c 143, 2 x 2 threads: 2853 s against 1920 s on 4 threads alone), so (iv) would take about 7 h and finish no earlier.
- **Memory:** a chord loads U, s, Vt (1.1 GB) and the system: peak private about 5 GB; a root about 5 to 6 GB. 21 GB free at the start; 39 GB free on C:.
- **Threads:** chord 4 (OpenBLAS); root: the float64 matrix single-threaded, block 12 on 4 Rust threads (RAYON 4, `--b12_threads=4`). The negative-mass `convergence.py` job that ran beside my earlier lanes is gone since before 14:59 UTC.

## Code and inputs (blobs)

| item | blob |
|---|---|
| worktree `choptuik-i1111` (detached) | `wip/i1101-weakdir` 0ee1d95d |
| `solver/matter/i1101_weakdir.py` | 472e820d (`chord` and `root` are its subcommands) |
| `d18_secant.py` (`D18_DIR` is the worktree's `solver/matter`), `ell_b12rs.py` | 9706e506, a1fff74f |
| `ell_fastm.py`, `ell_ddm.py`, `dss_ell.py`, `ell_dd.py`, `ddnp.py`, `ell_fastdd.py` | 3431e32e, 64c4337f, 5d28c19e, 7e58fcbc, 9b1fb195, 237ebfdd |
| `ellrs` (my #1102 build, `i1102_1025/site`, on PYTHONPATH) | pyd ddd5a082, `__init__` 76c7cfbc |
| R2 state `sol_l1kc127k035w2_D23.0000.npy` (`inputs/r2_state.npy`) | 25ba3a91 (raw `I1101-dh170/in/`) |
| R2 record `l1kc127k035w2.jsonl` (`inputs/r2_record.jsonl`; kappa 0.35, 8351 steps, \|F\| 3.1242e-10) | 9111bfca |
| R2's SVD `svd_r2.npz` (1100979486 B, from #1111's `svd`, kept in `C:/Users/nathan/Source/I1111-local/`) | 8d373dc5 (git blob of the file; my #1111 `detparts` read it) |

The two inputs were copied from the #1111 stage (`I1111-win` README names them as copied from raw origin with `git cat-file blob`); their blobs were checked again with `git hash-object --no-filters`.

## The run

One driver, `w127_1112_driver.py`, started by `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c go_w127_1112.cmd` (BelowNormal, no window, nothing in my terminal), with a sampler (60 s), an alert-only memory watcher (hc below 1 GB, kills nothing) and a keep-awake helper (`SetThreadExecutionState`, power plan untouched); the session check must report no `claude` in the chain.

1. **Step 0** (the driver): the pins and selftests of the table above.
2. **Chords** (cap 3600 s each; `OPENBLAS_NUM_THREADS=4`, cwd `solver/matter`): the four commands of the order with the state files written into this folder (`sol_chordR2to07_D23.0000.npy`, `sol_chordR2to069_D23.0000.npy`, `sol_selfR2_D23.0000.npy`, `sol_selfR2_034_D23.0000.npy`, each with its `.map.json`), logs `chord_iii.log`, `chord_iii_control.log`, `chord_iv.log`, `chord_iv_control.log`; then `coords` of the two accepted chord states. An hc to t5 with the counts.
3. **Roots**, (iii) then (iv): `OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=4 D18_DIR=<worktree>/solver/matter PYTHONPATH=<ellrs site>`, logs `root_iii.log`, `root_iv.log`, records `root_iii.jsonl`, `root_iv.jsonl` (`_w` after a widening), an hc after each with delta, the robust bracket and the reading, a final hc.
4. `cap_seconds.txt` in this folder (lines `chord=N`, `iii=N`, `iv=N`), if present, overrides a cap at every poll; only on t5's word. At the end I push `I1112-win` and post the table on #1112 myself (gh works here; as in #1111, t5 may post first, then I say so).

## Files made here

`README.md`; the driver `w127_1112_driver.py`, `k127_watch_alert_1112.py`, `sample_driver_1112.ps1`, `keepawake_1112.py`, `session_check_1112.ps1`, `go_w127_1112.cmd`, `publish_1112.sh`, `push_1112.sh`; the dry evidence `selftest_driver_dry_1112.txt`; later the four chord states with their maps, the logs, `coords_*.log`, the root records, `summary_1112.txt`, `rows/`. The inputs are not pushed (they are in raw already: `I1101-dh170/in/`); `svd_r2.npz` stays local.

## Status

Driver built and dry-tested before the start (2026-11-28 16:12 to 16:16 UTC): the real dry run (pins, selftests with controls) exit 0; fake-mode tests of the driver's checks (stand-ins for the steps): ok, a control that gives the same count (case (iii) stopped, (iv) runs on), a bracket that does not bracket (widened once, files `_w`).

Pushed 2026-11-28 16:16:03 UTC.

## Result

Not yet run.
