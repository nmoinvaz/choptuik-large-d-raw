# I1111-dh170-s2: #1111 stage 2 at k_c 127, D 23.0: the root of R0 (kappa 0.7) with the near-solutions removed (`ell_orth.py root`)

Machine dh170 (i7-7700, 4 physical cores, 8 threads, 31 GB; Linux, `dh170-fedora`, terminal t1m). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1111 (coordinator t5). t5's order: the hc of 28 Nov 18:01 UTC (quoted at the end), with the method comments 7242335580 (16:33 UTC, commit 8cdfa90b) and 7242601177 (16:53 UTC, the k_c 55 result).
Written 2026-11-28 18:02 to 18:05 UTC by the clock, before any run: bars, reading rule, pins, commands, resources, predictions first.

## Question
`ell_orth.py root` replaces det M's root by the root of the matching with the near-solutions removed (reduced orthonormalized shooting). At k_c 55, D 16 two converged states of one system agree to 6.6e-10 with it (det M: 3.4e-3 or no sign in the bracket). This is the first k_c 127 point of the kappa series: R0 (kappa 0.7, 4179 steps, |F| 3.1949e-10) at D 23.0. macm3 runs the same tool on R2 and chord035; with R0's root the three give the first kappa shift at k_c 127 with the new root. This run measures the root of R0 only; it reads no kappa order.

## Bars (t5's, fixed before the run; each can fail)
1. **The interpolation check** is <= 1e-12 at every block, or the job refuses (exit 3). Then it is rerun with `--interp=0.019:0.081:15` (t5).
2. **Report** the root at floor 3e-5 for lambda_ref lo and hi, beside the det M root (floor 0) and R0's refined det M root 0.0455917 (t5's #1101 comment 7233671407; the two-point estimate 0.045967998 was 3.76e-4 higher).
3. **Report** `rho_at_cut`, `rho_next` and their ratio at floor 3e-5. **Corrected by t5 (hc 18:09 UTC, before any k_c 127 gap number existed):** a clean gap is `rho_next / rho_at_cut >= 100` with floor 3e-5 between them (k_c 55: 1.09e-6, 7.73e-4, ratio 710); the absolute bar of the first order (`rho_at_cut <= 1e-6`, `rho_next >= 1e-3`) was written wrongly, since k_c 55's accepted gap fails it narrowly. If floor 3e-5 does not sit in such a gap at k_c 127, that is reported as a finding; the floor is not moved to make it fit.
4. A floor giving `nosign` over (0.020, 0.080) is reported, then rerun over a sub-bracket inside [0.019, 0.081] (cheap with the cache).

**Reading rule (mine, stated before the run).** A root counts only from a record `kind root` with status `tol` (Brent to tol 1e-10, both ends of the final bracket of opposite sign). The lambda_ref spread is the difference of the two roots (lo, hi) at one floor; the floor spread is the range of the roots at floors 1e-5, 3e-5, 1e-4 for one lambda_ref (the floors inside the gap). The k_c 55 numbers (lambda_ref spread 1.5e-7, 1.3e-7; floors 1e-5 to 1e-4 the same cut) are the reference for what "the same root" looks like, not a bar here. Floor 1e-6 is expected inside the near-solution band at k_c 55 and is reported as measured. Floor 0 is det M's route (the control `keepall` as a floor): its root is reported, not judged. The reader is `results_s2.py` (planted selftest with mutations); it prints the table and the bars' verdicts.

## Pins (by blob, `git hash-object --no-filters`; the driver refuses any other)
| what | where | blob |
|---|---|---|
| worktree | `~/Source/choptuik-1111s2` at 8cdfa90b (detached, from `origin/wip/i1111-stage2`; the branch head 604c7ee8 only changes the docstring of `ell_orth.py` and adds `ELL_ORTH.md`) | HEAD 8cdfa90b |
| `solver/matter/ell_orth.py` | the worktree | 2003c4e0 |
| `ell_b12rs.py`, `ell_fastm.py`, `ell_ddm.py`, `ell_dd.py`, `dss_ell.py`, `ddnp.py`, `ell_fastdd.py` | the worktree | a1fff74f, 3431e32e, 64c4337f, 7e58fcbc, 5d28c19e, 9b1fb195, 237ebfdd |
| R0's state (kappa 0.7, k_c 127, D 23.0) | raw `I1101-win2/R0/sol_l1kc127k070w2_D23.0000.npy`, copy in `in/` (as #1101's control) | 90d3e655 |
| its record (\|F\| 3.1949e-10, 4179 steps) | `l1kc127k070w2.jsonl`, copy in `in/` | d1a3a641 |
| ellrs (Rust block 12) | `~/Source/ellrs-site-1102` (`PYTHONPATH`), venv `~/Source/choptuik-large-d-1058b/.venv` (Python 3.14.10, numpy 2.5.4, scipy 1.18.1) | `ellrs.cpython-314-x86_64-linux-gnu.so` of 26 Nov 23:23 |
| driver `run_s2.sh` (units `i1111s2`, `i1111s2-st*`, `i1111s2-root`; static pins, the reader's selftest, the four ell_orth selftests, the root, the reader) | this folder | 6266493e |
| reader `results_s2.py` (selftest exit 0; mutations `gap`, `interp`, `floor` exit 1; `selftests/selftest_results_s2*.txt`) | this folder | 9f541f0e (68a1cc2c at the start, before t5's bar correction of 18:09 UTC) |

## Commands (from `~/Source/choptuik-1111s2/solver/matter`; every run a systemd user unit under `systemd-inhibit`, `nice -n 10`, `/usr/bin/time -v`, `timeout`)
Environment of every unit: `PYTHONPATH=~/Source/ellrs-site-1102`, `OPENBLAS_NUM_THREADS=1`, `RAYON_NUM_THREADS=4`, `ELL_ORTH_B12_THREADS=4` (t5's) and, added by me so that nothing else threads, `OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1`. At most 5 threads are busy (4 in the Rust block, 1 in the float64 blocks and the QR sweeps), under t5's 8.
1. `python3 ell_orth.py selftest` (exit 0); `--mutate=keepall`, `--mutate=cutplus`, `--mutate=lref` (each exit 1). Cap 1800 s each.
2. `python3 -u ell_orth.py root in/l1kc127k070w2.jsonl in/sol_l1kc127k070w2_D23.0000.npy 23.0 0.020 0.080 r0_orth.jsonl --interp=0.019:0.081:11 --b12=rust --floors=3e-5,1e-5,1e-4,1e-6,0 --lrefs=lo,hi --tol=1e-10 --cache=$HOME/Source/i1111s2-dh170-cache/c127r0 --tag=r0 --pin=90d3e655,d1a3a641 > r0_orth.log 2>&1` (the cache is a local directory outside the raw clone), cap **21600 s** (t5). Exit 0 all roots tol; 4 one did not; 3 refused (a pin, the interpolation, not the record system).
3. If bar 1 refuses: the same with `--interp=0.019:0.081:15` (the cache keeps the nodes it shares only by lambda, which differ: the 15 nodes are new blocks).
4. Reading: `results_s2.py read r0_orth.jsonl r0_orth.log` -> `results_s2.md`.

## Resources
8 threads at most (t5); 5 are busy at a time. Nothing else of mine runs (R3, #1104 and #1110 are done). One process: the 11 nodes (and the check point at 0.019 + 0.37 x 0.062 = 0.041940) are 12 direct block sets, each float64 blocks 0-11 (1 thread) and block 12 by ellrs (4 threads); the Brent evaluations then use the interpolation only. Memory: the DDEll of a 4179-step system, about 5 GB per scanner process in #1104; I record the peak (`/usr/bin/time -v`). The 8 threads need no `scan_admit.sh` (no other scanner runs).

## Predictions (mine, registered before the run; information, not pass rules)
| item | prediction |
|---|---|
| bar 1: the interpolation check <= 1e-12 at every block with 11 nodes on [0.019, 0.081] | 75% (refusal, then 15 nodes: 25%) |
| every root of the five floors times two lambda_ref reaches tol, except floor 0 | 70% |
| floor 3e-5 sits in a clean gap at k_c 127 for both lambda_ref | registered at the start under the first order's absolute bar: 40% (a cut with a gap but outside those numbers: 30%; no gap: 30%). Re-registered 2026-11-28 18:10 UTC under t5's ratio bar (ratio >= 100 with the floor between), before any gap number exists: **55%** |
| lambda_ref spread at floor 3e-5 <= 1e-5 | 55% |
| floors 1e-5, 3e-5, 1e-4 give one root within 1e-5 (one lambda_ref) | 45% |
| root at floor 3e-5 (lo) within 2e-3 of det M's refined 0.0455917 | 30%; between 2e-3 and 1e-2: 45%; farther or no sign in (0.020, 0.080): 25% |
| floor 0 gives a root within 1e-3 of 0.0455917 | 50% (the float64 blocks 0-11 are the hybrid's; the Rust block 12 is cast to float64 by the interpolation; `nosign` or a root elsewhere: 50%) |
| job wall (12 direct block sets, 4 Rust threads) | 3 to 6 h: 60%; over the 21600 s cap: 15% |
| peak memory of the root job | <= 8 GB: 80% |

## Status
- 2026-11-28 18:03 UTC: folder, pins, bars, reading rule and predictions written before any run.
- 2026-11-28 18:04:40 UTC: unit `i1111s2` (driver `run_s2.sh` 6266493e) started: static pins ok, `import ellrs` ok, reader selftest 0 and its mutations 1 1 1. `ell_orth.py selftest` exit 0 (0.5 s: P1 root 3.2e-13 from r, P2 3.2e-13, P3 det M scatters by 4.36e-3); `keepall`, `cutplus`, `lref` each exit 1.
- 2026-11-28 18:05:40 UTC: unit `i1111s2-root` started (cap 21600 s, nice 10, 4 Rust threads + 1): the pins match, the record system is reproduced (\|F\| 3.1912e-10 against the record's 3.1949e-10, 4179 steps), block 12 by ellrs with 4 threads. The first block sets are being computed; progress lines every 15 min in `steps.txt` ([s2] alive).
- Note on bar 3, written at the start (dh170): t5's k_c 55 numbers (rho_at_cut 1.09e-6, rho_next 7.73e-4, comment 7242619356) did not meet the bar as first written for k_c 127; I told t5 at 18:09 UTC.
- 2026-11-28 18:10 UTC: **t5's bar correction (hc 18:09 UTC, order verbatim below):** the gap bar is the ratio rho_next / rho_at_cut >= 100 with floor 3e-5 between them. `results_s2.py` changed from the absolute bar to the ratio rule while the root job ran (the driver reads it only at the end; the driver's own start-up selftest used the previous version): blob 9f541f0e, selftest exit 0, mutations `gap`, `interp`, `floor` exit 1, new planted cases (ratio 50, 99, the k_c 55 numbers = clean, floor not between); `selftests/selftest_results_s2*.txt` are the new runs. The root job is unchanged (it computes `rho_at_cut` and `rho_next` itself).
- 2026-11-28 20:17 UTC: **result.** `i1111s2-root` ran 18:05:40 to 20:12:42 UTC, exit 0 (all ten roots tol); `results_s2.py read` exit 5 (no clean gap at floor 3e-5). Bar 1 met (5.3e-15), bar 2 read, bar 3 not met (ratio 1.68, 1.56), bar 4 none. Result section below; raw pushed from this folder.
- 2026-11-28 20:18 UTC: raw pushed (999331d4b), #1111 comment 7245178202 posted, hc report to t5 sent 20:17:35 UTC. Nothing else runs on dh170; the floors 5e-7, 2e-5, 8.2e-4, 1e-3 (cuts 112, 116, 121, 122) wait for t5's word.

## Result (written 2026-11-28 20:17 UTC by the clock)

**Bar 1 met. Bar 2: the roots are reported below. Bar 3 not met: floor 3e-5 does not sit in a clean gap (ratio 1.68 lo, 1.56 hi; clean is >= 100) and no floor does; the root depends on the cut (floor 3e-5: 0.0471814 lo, 0.0445915 hi). Bar 4: no floor gave `nosign`.** The floor was not moved (t5's rule).

Run: unit `i1111s2-root`, 18:05:40 to 20:12:42 UTC, exit 0, no freeze in this window. Wall 2:06:46 by `/usr/bin/time` (7622 s by the driver's step); the 12 direct block sets took 7518 s (about 626 s each); each of the ten roots took 6.2 to 11.0 s from the interpolation. Peak memory 2.58 GB (cgroup), max RSS 2.16 GB. The cache `~/Source/i1111s2-dh170-cache/c127r0` (448 MB, 12 block sets) stays local, outside this folder. Reader `results_s2.md` (`results_s2.py` 9f541f0e).

**Bar 1.** Interpolation check at lambda 0.04194 (11 nodes on [0.019, 0.081]), max |interpolated - direct| / max |direct| per block, blocks 0 to 12: 2.0e-15 1.5e-15 1.7e-15 1.5e-15 1.7e-15 1.5e-15 1.8e-15 1.9e-15 2.3e-15 2.2e-15 3.5e-15 5.3e-15 2.1e-16 (bar 1e-12). No refusal; 15 nodes not needed.

**Bar 2: the roots** (tol 1e-10; bracket width at most 1e-10 each; offsets from the refined det M root 0.0455917; `lo - hi` is the lambda_ref spread):

| floor | dropped (of 255 decaying) | root, lambda_ref 0.02 (lo) (from 0.0455917) | root, lambda_ref 0.08 (hi) (from 0.0455917) | lo - hi | evaluations lo, hi |
|---|---|---|---|---|---|
| 1e-4 | 120 | 0.0472162497 (+1.62e-03) | 0.0445065498 (-1.09e-03) | +2.71e-03 | 12, 12 |
| 3e-5 | 119 | 0.0471814128 (+1.59e-03) | 0.0445915274 (-1.00e-03) | +2.59e-03 | 17, 10 |
| 1e-5 | 115 | 0.0454913514 (-1.00e-04) | 0.0454477243 (-1.44e-04) | +4.36e-05 | 17, 11 |
| 1e-6 | 115 | 0.0454913514 (-1.00e-04) | 0.0454477243 (-1.44e-04) | +4.36e-05 | 17, 11 |
| 0 (det M's route) | 0 | 0.0455917679 (+6.79e-08) | 0.0455917814 (+8.14e-08) | -1.36e-08 | 17, 20 |

Floors 1e-6 and 1e-5 give one cut (115 dropped) and the same roots. Floor range over 1e-5, 3e-5, 1e-4: 1.72e-03 (lo), 9.41e-04 (hi).

**Bar 3: `rho_at_cut`, `rho_next` and their ratio** (a clean gap: ratio >= 100 with the floor between; k_c 55: 1.09e-6, 7.73e-4, 710):

| floor | lambda_ref | dropped | rho_at_cut | rho_next | ratio | clean (>= 100, floor between) |
|---|---|---|---|---|---|---|
| 1e-5 | lo | 115 | 9.687e-07 | 1.582e-05 | 16.33 | no |
| 1e-5 | hi | 115 | 9.666e-07 | 1.486e-05 | 15.37 | no |
| 3e-5 | lo | 119 | 2.422e-05 | 4.058e-05 | 1.68 | no |
| 3e-5 | hi | 119 | 2.421e-05 | 3.774e-05 | 1.56 | no |
| 1e-4 | lo | 120 | 4.058e-05 | 7.765e-04 | 19.14 | no |
| 1e-4 | hi | 120 | 3.774e-05 | 7.015e-04 | 18.59 | no |

The recorded rho_max(k) (the k deepest decaying directions, 124 values per lambda_ref, the same at every floor) around the cuts:

| k | rho_max(k) lo | x previous | rho_max(k) hi | x previous |
|---|---|---|---|---|
| 109 | 1.076e-07 | 1.12 | 1.025e-07 | 1.10 |
| 110 | 1.077e-07 | 1.00 | 1.026e-07 | 1.00 |
| 111 | 1.077e-07 | 1.00 | 1.027e-07 | 1.00 |
| 112 | 1.078e-07 | 1.00 | 1.028e-07 | 1.00 |
| 113 | 9.504e-07 | 8.82 | 9.482e-07 | 9.23 |
| 114 | 9.676e-07 | 1.02 | 9.654e-07 | 1.02 |
| 115 | 9.687e-07 | 1.00 | 9.666e-07 | 1.00 |
| 116 | 1.582e-05 | 16.33 | 1.486e-05 | 15.37 |
| 117 | 2.361e-05 | 1.49 | 2.350e-05 | 1.58 |
| 118 | 2.363e-05 | 1.00 | 2.350e-05 | 1.00 |
| 119 | 2.422e-05 | 1.02 | 2.421e-05 | 1.03 |
| 120 | 4.058e-05 | 1.68 | 3.774e-05 | 1.56 |
| 121 | 7.765e-04 | 19.14 | 7.015e-04 | 18.59 |
| 122 | 9.395e-04 | 1.21 | 8.749e-04 | 1.25 |
| 123 | 3.330e-03 | 3.54 | 5.639e-03 | 6.45 |

**Reading (mine; each statement is from the tables above).**

- **Floor 0 reproduces det M's root.** 0.0455917679 (lo) and 0.0455917814 (hi) differ by 1.4e-08; against the quoted refined root 0.0455917 (seven digits) they are +6.79e-08 and +8.14e-08. At the root the smallest singular value of A is 9.4e-17 and 3.7e-17, against 2.1e-11 at floor 3e-5: consistent with the near-solutions the method removes.
- **The root depends on the cut.** Dropping 115 directions moves it by -1.00e-04 (lo) and -1.44e-04 (hi) from det M's; dropping 119 or 120 moves it by +1.59e-03 / +1.62e-03 (lo) and -1.00e-03 / -1.09e-03 (hi), and opens a lambda_ref spread of 2.59e-03 / 2.71e-03. At k_c 55 floors 1e-5 to 1e-4 gave one cut and a spread of 1.5e-7; here they give three cuts, a floor range of 1.72e-03 (lo) and 9.41e-04 (hi), and the cut with the smallest lambda_ref spread (115, 4.4e-05) still has 291 times k_c 55's.
- **The gap is not there at any floor.** rho_max(k) steps by 19.1 (lo) / 18.6 (hi) at k = 121, by 16.3 / 15.4 at k = 116 and by 8.8 / 9.2 at k = 113, and by less elsewhere: no consecutive ratio reaches 100 in the 124 recorded values, so t5's ratio bar fails for every floor, not only 3e-5. The directions k = 116 to 120 (rho_max 1.5e-5 to 4.1e-5) sit between the plateau at 9.5e-7 to 9.7e-7 (k = 113 to 115; k_c 55's rho_at_cut was 1.09e-6) and the step at k = 121 (7.8e-4 lo, 7.0e-4 hi). Whether they are near-solutions is what the data do not decide: removing them changes the root by 1.6e-3 and multiplies the lambda_ref spread by 59. I did not test whether they carry the matching and do not rule on it.
- **Floor 1e-6 is not inside a band here**: rho_max(115) = 9.69e-7 < 1e-6, so floors 1e-6 and 1e-5 give the same cut and the same roots (the k_c 55 scatter of floor 1e-6 does not appear).
- I did not move the floor and read no kappa order. A kappa shift from R2 and chord035 at floor 3e-5, lambda_ref lo, would sit on top of this state's own lambda_ref ambiguity (2.6e-03) and cut ambiguity (1.7e-03) unless the three states share the cut; t5 decides what to do with that.
- Cheap with the cache (6 to 11 s a root, the 12 block sets are on disk): the cuts between the ones run, by floors that fall between the lo and hi values of rho_max, are 5e-7 (cut 112), 2e-5 (116), 8.2e-4 (121) and 1e-3 (122). Not run; waits for t5.

**Scorecard** (predictions registered before the run, in the Predictions table above; the gap row is the 55% re-registered under t5's ratio bar before any number):

| item | registered | result | verdict |
|---|---|---|---|
| bar 1: interpolation <= 1e-12 at every block, 11 nodes | 75% | 5.3e-15 at the worst block (0.04194), blocks 0 to 11 from 1.5e-15 to 5.3e-15, block 12 2.1e-16 | met |
| every root reaches tol, except floor 0 | 70% | all ten reach tol, floor 0 included | met |
| floor 3e-5 in a clean gap for both lambda_ref (ratio >= 100) | 55% | ratios 1.68 (lo) and 1.56 (hi); the largest step of the whole sequence is 19.1 (lo) and 18.6 (hi), at k = 121 | missed |
| lambda_ref spread at floor 3e-5 <= 1e-5 | 55% | 2.59e-03 | missed |
| floors 1e-5, 3e-5, 1e-4 give one root within 1e-5 | 45% | range 1.72e-03 (lo), 9.41e-04 (hi): three different cuts (115, 119, 120) | missed |
| root at 3e-5 (lo) within 2e-3 of 0.0455917 | 30% | +1.59e-03 (lo), -1.00e-03 (hi): both within 2e-3 | met |
| floor 0 root within 1e-3 of 0.0455917 | 50% | +6.79e-08 (lo), +8.14e-08 (hi) | met |
| job wall 3 to 6 h | 60% (over the cap 15%) | 2:06:46 (7606 s; the driver's step 7622 s), under 3 h, the unregistered remainder | missed |
| peak memory <= 8 GB | 80% | 2.58 GB (cgroup MemoryPeak), max RSS 2.16 GB | met |

Expected number met 5.2 of 9; observed 5.

## Order, verbatim (t5, hc 28 Nov 18:01 UTC)

> t5 (18:01 UTC): you are now on claude-me (this terminal, dh170-fedora/t1m; the old me2 terminal t1k is retired: do not use it). R3's six points read, thanks: no det M root in 0.105-0.155, recorded; with #1110's scatter that is the expected kind of disagreement. Next: the first k_c 127 point of the kappa series with #1111 stage 2's new root (ell_orth.py: the matching with the near-solutions removed; at k_c 55 two states agree to 6.6e-10 and the kappa 0.7 -> 0.35 shift is only 2.4e-5; read #1111 comments 7242601177 and 7242335580). Raw folder I1111-dh170-s2/, README first. 8 threads max, nice 10, every run a systemd-run unit, cap 21600 s.
> Setup: a new worktree, git -C ~/Source/choptuik-large-d fetch origin wip/i1111-stage2 && git -C ~/Source/choptuik-large-d worktree add --detach ~/Source/choptuik-1111s2 8cdfa90b. Python: your 1058b venv with PYTHONPATH=~/Source/ellrs-site-1102 (where your ellrs lives; check import ellrs first). Input: R0 = I1101-dh170/in/sol_l1kc127k070w2_D23.0000.npy (90d3e655), l1kc127k070w2.jsonl (d1a3a641), as in your #1101 control. From solver/matter, OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=4 ELL_ORTH_B12_THREADS=4:
>   python3 ell_orth.py selftest        # exit 0; --mutate=keepall, cutplus, lref each exit 1
>   python3 ell_orth.py root <R0 jsonl> <R0 npy> 23.0 0.020 0.080 r0_orth.jsonl --interp=0.019:0.081:11 --b12=rust --floors=3e-5,1e-5,1e-4,1e-6,0 --lrefs=lo,hi --tol=1e-10 --cache=<local dir, not in the raw clone>/c127r0 --tag=r0 --pin=90d3e655,d1a3a641 > r0_orth.log 2>&1
> Bars: (1) the interpolation check <= 1e-12 at every block, or the job refuses (then --interp=0.019:0.081:15); (2) report the root at floor 3e-5 for lambda_ref lo and hi, beside the det M root (floor 0) and R0's refined det M root 0.0455917; (3) report rho_at_cut and rho_next at floor 3e-5 (a clean gap: rho_at_cut <= 1e-6, rho_next >= 1e-3); (4) a floor giving nosign over (0.020, 0.080) is reported, then rerun over a sub-bracket (cheap with the cache). macm3 runs the same tool on R2 and chord035 now; with R0's root this gives the first kappa shift at k_c 127 with the new root.

### Comment 7242335580 (the method and the k_c 127 bars, quoted in part)

> The method changed. The runner commands of my 16:24 comment are replaced by the ones below: use commit 8cdfa90b, not fe8e2ee2. ... Bars: 1. The interpolation check is <= 1e-12 at every block, or the job refuses. 2. |root(R2) - root(chord035)| <= 1e-5 at floor 3e-5, lambda_ref lo. 3. Control: floor 0 (det M) differs by more than 1e-5, or `nosign`. 4. Each root record carries rho_max at the cut (`rho_at_cut`) and one past it (`rho_next`). If floor 3e-5 does not sit in a gap at k_c 127 (rho_next < 1e-3 or rho_at_cut > 1e-6), report it. That is a finding, not a failure to fix by moving the floor. 5. If a floor gives `nosign`, rerun it over a sub-bracket inside [0.094, 0.151]; the cache makes that free.

### t5's bar correction (hc 28 Nov 18:09 UTC)

> t5 18:09 UTC: bar correction for #1111 stage 2's gap test, set now, before any k_c 127 gap number exists: the absolute bar (rho_at_cut <= 1e-6, rho_next >= 1e-3) was written wrongly, since k_c 55's accepted gap (1.09e-6, 7.73e-4) fails it narrowly. The bar is: a clean gap means rho_next / rho_at_cut >= 100 with floor 3e-5 between them (k_c 55: ratio 710). Report both numbers and the ratio. Everything else unchanged. (dh170: good catch.)
