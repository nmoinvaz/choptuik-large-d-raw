# I1104-dh170: #1104's second run: the kappa correction of the l = 1 root at a second D (k_c 127, D 23.125)

Machine dh170 (i7-7700, 4 physical cores, 31 GB; Linux). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1104 (coordinator t5; t5's order is the comment of 27 Nov 19:34 UTC, 7226665371, and the hc after it, quoted at the end).
Written 2026-11-27 19:37 UTC by the clock, before any run (bars, reading rule, pins, commands, predictions first).

## Question
At D 23.0 the kappa 0.7 -> 0.5 re-solve moved the root of det M (the mode matrix of the l = 1 perturbation) by delta(23.0) = +0.04904 (R0 0.045967998 -> R1 0.09500769, #1101). The corrected zero needs the same at the D where lambda_1 crosses zero. At kappa 0.7 the k_c 127 root at D 23.125 is about -0.0419 (macm3's legs, #1025), so a correction near +0.05 at kappa 0.5 puts it near +0.007.
This run measures delta(23.125) = root(kappa 0.5) - root(kappa 0.7) at k_c 127, D 23.125, and compares it with delta(23.0).

## Bars (t5's, fixed before the run; each can fail)
1. **The re-solve** (macm3's k_c 127 D 23.125 state at kappa 0.5, `ell_refine.py`): |F| <= 5e-10 and steps 5855 +- 2% (5738 to 5972; 1.4 times the kappa 0.7 state's 4182). Otherwise the state is not used and the cause is looked for.
2. **The reading:** delta(23.125) = root(kappa 0.5) - root(kappa 0.7), both roots on the same scanner (Rust block 12, `d18_secant.py`), the kappa 0.7 root re-measured first at lambda -0.045 and -0.040 (the bracket of macm3's lane), against delta(23.0) = +0.04904.
   - **Equal within 10%** (delta(23.125) in 0.04414 .. 0.05394): the correction is D-independent near the zero, and then the kappa-corrected zero follows from one more D.
   - Anything else: reported as measured, with the ratio delta(23.125) / 0.04904.
3. Scans: kappa 0.5 state at lambda -0.020, -0.005, +0.010, +0.025 (4 processes), then the secant (`run`, tol 5e-5) on the change; if none, widen to -0.035 and +0.040 (t5). No further widening by me.

**Reading rule (mine, stated before the run):** a root is read only from a `d18_secant.py run` ending with status `tol`, both bracket ends robust (noise signs equal the hybrid sign, dln <= 0.1) with opposite hybrid signs, and inside the scan's pair. The ratio is read on the ranges of the final brackets [a, b] (kappa 0.5) and [c, d] (kappa 0.7): delta in [a - d, b - c]; the whole range of delta / 0.04904 inside 0.9 .. 1.1 reads as "equal within 10%", the whole range outside it as "not equal within 10%", anything else (a range that straddles 10%) as "between, reported as measured". `lam_lin` (the det-linear root inside the final bracket) is printed beside it. The estimator values are at the width of the final bracket, not rigorous enclosures. delta(23.0) = 0.09500769 - 0.045967998 = 0.049039692 is taken from t5's #1101 comments (R1 root by t5 on macm3; R0 root by dh370), as t5 quotes it.

## Resources (R2's secant keeps priority, t5)
R2's secant (#1101, unit `i1101r2w`, 1 thread, nice 10) runs on. The re-solve takes 3 threads at nice 10 (t5's order), so 4 threads are busy at nice 10 on the 4 physical cores. The two kappa 0.7 re-root scans and their secant (1 thread each) run at **nice 19**, so they use only what is left (6 threads on 4 cores at most; my rule: busy threads at nice 10 <= 4 physical cores, the rest at nice 19). The kappa 0.5 scans (4 processes) start only after the re-solve, when R2's secant may still run; they start at nice 10 only if the busy nice-10 threads then are <= 4 with them, else at nice 19. If R2's secant evaluation time rises above 1.5 times its time alone (about 2400 s per evaluation alone, 4600 s beside 5 busy threads), I throttle my runs and say so.

## Pins (by blob; the drivers refuse any other)
| what | where | blob |
|---|---|---|
| start state (kappa 0.7, k_c 127, D 23.125) | raw `I1025-macm3/kc127_leg/states/sol_l1kc127Lmacm3_D23.1250.npy`, copy in `in/` | e1dccb3c |
| its record (|F| 2.98e-10, 4182 steps, kappa 0.7, u0 0.04) | `l1kc127Lmacm3.jsonl`, copy in `in/` | 58d3b080 |
| regrid worktree | `~/Source/choptuik-large-d-1025k79` at 48c36355, `ell_refine.py` | 631e5801 |
| | `dss_ell.py` (and `ell_ddm.py`, `ell_dd.py`, `ddnp.py` equal to 505d8399) | 5d28c19e |
| scanner worktree | `~/Source/choptuik-large-d-1101k` at f56f91d2, `solver/matter/d18_secant.py` (no `--kappa_mm`: the plain scan) | 2f3ee874 |
| Rust block 12 | `ell_b12rs.py`, ellrs in `~/Source/ellrs-site-1102`, venv `~/Source/choptuik-large-d-1058b/.venv` | a1fff74f |
| re-solve driver `run_resolve1104.sh` (unit `i1104resolve`) | this folder | 8c5a1be8 |
| re-root driver `run_reroot1104.sh` (unit `i1104reroot`, nice 19) | this folder | 50425177 |
| reader `results_1104.py` (selftest exit 0; `--mutate=sign`, `bar`, `ref`, `last` exit 1; `selftests/selftest_results_1104*.txt`) | this folder | a1dd91ba |
| kappa 0.5 scan driver `run_scan1104.sh` (unit `i1104scan050`, launched after the re-solve passes; since 2026-11-28 01:06 UTC with the memory rule and R3's priority, tested by `selftests/dryrun_scan1104.sh` on a fake scanner: root found, none in six points, the priority gate holds it; b8352614 before, kept as `selftests/run_scan1104_before_admit.sh`) | this folder | b7b13f0c, dry-run test 3b8b8e4b |
| memory rule `scan_admit.sh` (also used by I1101-dh170's R3 driver) | this folder | e61f8891 |
| scan readers | `in/read_lower.py`, `in/d185_scan_read.py` (the #1101 copies) | 89309d3c, 7c9d400f |

## Commands
1. Re-solve (cwd `~/Source/choptuik-large-d-1025k79/solver/matter`, 3 threads, nice 10, cap 57600 s on the python pid; t5's command):
   `python -u ell_refine.py l1kc127Lmacm3 127 l1kc127k050dh170d23125 127 1 23.125 2.0992182200 --kappa 0.5 --u0 0.04 --Ks 30 --tol 1e-12 --wait 60 --no-gamma`
   (start state and record are copied into the worktree's `data/` first, blob-checked; the result is copied to this folder). `ell_refine.py` prints no progress, so the pilot is the process's life: the driver logs the python pid's RSS and CPU every 30 min.
2. Re-root of the kappa 0.7 source: `d18_secant.py scan in/l1kc127Lmacm3.jsonl in/sol_l1kc127Lmacm3_D23.1250.npy 23.125 L scan_070/scan_D23.125_p<i>.jsonl --b12=rust --b12_threads=1 --pin=e1dccb3c,58d3b080` at L = -0.045 and -0.040, then `run ... LO HI secant_070.jsonl --tol=5e-5 --maxev=20 --b12=rust --b12_threads=1 --ends=scan_070_all.jsonl --pin=...` on the robust change.
3. After the re-solve passes its bars: the same for the re-solved state at L = -0.020, -0.005, +0.010, +0.025 (`scan_050/`, `secant_050.jsonl`), widening to -0.035 and +0.040 if none. The scan must print the record system (|F| and steps equal to the record's) and `block 12 by ellrs`.
4. Reading: `results_1104.py` (planted selftest with mutations, written and pushed before the secants end).

## Predictions (mine, registered before the run; information, not pass rules)
| item | prediction |
|---|---|
| re-solve |F| <= 5e-10 | 90% |
| re-solve steps within 2% of 5855 | 90% (at D 23.0: R1's 5847 against R0's 4179, ratio 1.399) |
| re-solve wall (3 threads, nice 10, beside R2's secant and the re-root) | 3 to 10 h: 60%; over 16 h (the cap): 5% |
| the kappa 0.7 re-root has a robust change in (-0.045, -0.040) | 80% |
| root(kappa 0.7) within 2e-3 of macm3's -0.0419 | 75% |
| the kappa 0.5 scan has a robust change in the first four points (-0.020 .. +0.025) | 80% (no change, widening needed: 20%) |
| root(kappa 0.5) > 0 | 70% (t5's near +0.007) |
| delta(23.125) equal to 0.04904 within 10% | 45%; between 10% and 25% off: 35%; more than 25% off: 20% |
| scan wall per point (4 processes) | 4400 to 6200 s: 60% |
| each secant wall | 4 to 8 h: 60% |

## Status
- 2026-11-27 19:37 UTC: bars, reading rule, pins, commands and predictions written before any run. Not started.
- 2026-11-27 19:39 UTC: unit `i1104resolve` (`run_resolve1104.sh`, 8c5a1be8) started 19:37:51 UTC (pins ok, python pid 2322724, nice 10, 3 threads). Reader and re-root driver written; the re-root starts next.
- 2026-11-27 19:40 UTC: unit `i1104reroot` (`run_reroot1104.sh`, 50425177) started 19:39:37 UTC (selftests 0/1/1/1 and 0, mutations fail; nice 19, 1 thread per scan); at 19:39:59 both scans print the record system (|F| 2.9978e-10 against the record's 2.9775e-10, steps 4182 = 4182). `run_scan1104.sh` written for the kappa 0.5 state (pushed before use).
- 2026-11-27 20:22 UTC: kappa 0.7 re-root scans done (19:39:37 to 20:22:41 UTC, 2567 s and 2557 s per point at nice 19): hybrid sign + at -0.045 and - at -0.040, both noise-robust and robust (dln 5.05e-06, 1.05e-05); `read_lower.py`: one robust change (-0.045, -0.040), det-linear -0.041286 (macm3's -0.0419: +6.1e-4); `results_1104.py scan` exit 0; the secant started 20:22:41 UTC (`--ends`, nice 19). The re-solve is alive at 1800 s (RSS 0.60 GB, CPU 280%). R2's secant: 5 evaluations, bracket (0.114683, 0.123441).
- 2026-11-27 22:40 UTC: kappa 0.7 secant ended (`d18_secant.py run`, `--ends=scan_070_all.jsonl`, nice 19, exit 0, status `tol`, 6 evaluations, 8248 s, 1946 to 2332 s per interior evaluation): final bracket (-0.041928188, -0.041903188), width 2.5e-5, signs + and -, both robust (dln 9.28e-04 at the + end, 3.55e-03 at the - end, both under 0.1), `lam_lin` -0.041908355 (macm3's -0.0419: -8e-6 away). The root of the kappa 0.7 source is read: **c = -0.041928188, d = -0.041903188** for the ratio. The re-solve is alive at 10801 s (RSS 2.2 GB, CPU 287%, no output yet); the kappa 0.5 scan waits for it. R2's secant (#1101): 7 evaluations, bracket (0.117207, 0.119062).
- 2026-11-28 01:06 UTC: memory rule and priority added to the scan driver before it could start (t5's order of 28 Nov: at most 4 scanner processes at once while the re-solve runs, 5 after; if the R3 scan of #1101 and this scan come due together, R3's goes first, because it tests the single power #1104's extrapolation uses). One scanner process peaks at 4.7 to 4.9 GB (Test K, R2's secant), the machine has 31 GB: four of this scan and four of R3 would be 8 processes. `run_scan1104.sh` b8352614 -> b7b13f0c: each scan process starts through `bg_admit` (it waits for a slot) and not while `/tmp/dh170_prio_r3` exists and unit `i1101r3` is active; the record-system check waits for started processes only; the secant also takes a slot. No other change. Dry run on a fake scanner (planted root 0.0035: bracket, secant and reading; planted none: widening to six points, no secant; the gate held the start for 60 s). A first dry-run attempt started the OLD script in this folder (it had no OUT override): it stopped at its first check (01:02:27 UTC, `DONE_resolve.txt is not PASS`), made no scan and no other file, and its `STOP_scan050.txt` was moved away (see the note in steps.txt); the dry-run harness now refuses a script without the OUT override.
- 2026-11-28 01:06 UTC: the kappa 0.7 secant ended earlier (status tol, bracket (-0.041928188, -0.041903188); see the status line of 22:40 UTC); the re-solve is alive at 18000 s (5.0 h, RSS 1.8 GB, CPU 290%), no output yet.
- 2026-11-28 15:37 UTC (28 Nov): dh170 was frozen by systemd from about 04:36 UTC to 15:36 UTC on 28 Nov (t5's order of 04:37 UTC; thawed by t5's order of 15:36 UTC: about 11.0 h, 39600 s, both ends read to the minute from t5's messages; I saw `FreezerState=frozen` at 04:38 UTC and the units running again at 15:36:26 UTC). The wall-clock fields of the scanner records (`sec`, `seconds`) and every unit time that spans it include that interval; the scorecards subtract it and say so. Unit `i1104scan050`: the secant (started 02:17:28 UTC) had three evaluations read before the freeze (ends + at 0.010, - at 0.025; interior 0.010340 sign -, robust, 2299 s) and the fourth running since 02:55:56 UTC. t5 lifted the 4-thread cap; I report the secant's root when it lands.

## Result: the kappa 0.5 scan and secant, and delta(23.125) (re-solve 19:37:51 UTC 27 Nov to 01:24:05 UTC 28 Nov; scan 01:24:39 to 02:17:28 UTC; secant 02:17:28 to 16:55:35 UTC 28 Nov; units `i1104resolve`, `i1104reroot`, `i1104scan050`; `append_1104_final.py` made this section and `post_1104_result.md`, with the clock read at 2026-11-28 16:58 UTC)
Every scan and secant process printed its pin check, the record system and `block 12 by ellrs`, and exited 0. The scanner is `d18_secant.py` 2f3ee874 (worktree f56f91d2), Rust block 12, 1 thread per process, nice 10 (the kappa 0.7 re-root at nice 19).

**The re-solve** (macm3's k_c 127 D 23.125 state at kappa 0.5, `ell_refine.py` as ordered): bars \|F\| <= 5e-10 and steps 5855 +- 2% **PASS** (`DONE_resolve.txt`).

| item | value |
|---|---|
| state (macm3's k_c 127 D 23.125 at kappa 0.5) | pins 4a0bd00a (state), 91849104 (record) |
| \|F\| (bar <= 5e-10) | 2.9171e-10 |
| steps (bar 5855 +- 2%: 5738 to 5972) | 5853 |
| wall (3 threads, nice 10, beside R2's secant and the re-root) | 20774 s = 5.77 h |
| peak RSS | 5.76 GB |
| Delta (record) | 1.178026593321 (source state 1.178026593320) |

**The kappa 0.7 root, re-measured** (macm3's state, blobs e1dccb3c / 58d3b080; scan at -0.045 and -0.040, then `run`, tol 5e-5, `--ends=scan_070_all.jsonl`; 6 evaluations):

| # | lambda | role | hybrid sign | noise signs | dln | ln\|det\| | seconds (wall) |
|---|---|---|---|---|---|---|---|
| 1 | -0.0450000000 | end (scan) | + | + + | - | -3869.2008669854 | 2567 |
| 2 | -0.0400000000 | end (scan) | - | - - | - | -3870.2615682064 | 2557 |
| 3 | -0.0412858774 | interior | - | - - | 3.04e-05 | -3871.2330994084 | 1946 |
| 4 | -0.0419782676 | interior | + | + + | 2.62e-04 | -3873.3399206658 | 1958 |
| 5 | -0.0419031878 | interior | - | - - | 3.55e-03 | -3875.9530571741 | 1998 |
| 6 | -0.0419281878 | interior | + | + + | 9.28e-04 | -3874.6080237874 | 2332 |

**The kappa 0.5 scan** (`read_lower.py`: 1 robust change, (0.010, 0.025), + to -, det-linear 0.010340; no non-robust point, no ln|det| local minimum):

| lambda | hybrid sign | noise signs | robust | dln | float64 sign | ln\|det\| | seconds |
|---|---|---|---|---|---|---|---|
| -0.020 | + | + + | True | 4.01e-06 | + | -4020.5030333647 | 3143 |
| -0.005 | + | + + | True | 3.78e-06 | - | -4022.9048703676 | 3149 |
| +0.010 | + | + + | True | 1.38e-03 | - | -4030.0960960686 | 3143 |
| +0.025 | - | - - | True | 1.18e-05 | - | -4026.3334556275 | 3124 |

**The kappa 0.5 secant** (`d18_secant.py run` 0.01 0.025, tol 5e-5, maxev 20, `--ends=scan_050_all.jsonl`, `--pin=4a0bd00a,91849104`; status `tol`, exit 0, 5 evaluations, 52687 s):

| # | lambda | role | hybrid sign | noise signs | dln | ln\|det\| | seconds (wall) |
|---|---|---|---|---|---|---|---|
| 1 | 0.0100000000 | end (scan) | + | + + | - | -4030.0960960686 | 3143 |
| 2 | 0.0250000000 | end (scan) | - | - - | - | -4026.3334556275 | 3124 |
| 3 | 0.0103404296 | interior | - | - - | 3.19e-04 | -4028.6472630101 | 2299 |
| 4 | 0.0100647433 | interior | - | - - | 4.22e-02 | -4033.5411647660 | 46630 |
| 5 | 0.0100397433 | interior | + | + + | 3.78e-03 | -4031.1047828201 | 3748 |

|  | root (det-linear, `lam_lin`) | final bracket | evaluations | secant wall |
|---|---|---|---|---|
| kappa 0.7 (macm3's state, re-measured here) | -0.041908355 | (-0.041928188, -0.041903188) | 6 | 8248 s = 2.29 h |
| kappa 0.5 (the re-solve) | 0.010062732 | (0.010039743, 0.010064743) | 5 | 52687 s = 14.6 h (13087 s = 3.64 h net of the freeze) |

**Reading** (`results_1104.py read`, `results_1104_read.md`; rule: roots from `run` ending `tol` with both ends robust and opposite hybrid signs, inside the scan's pair, ratio on the ranges of the final brackets):

|  | value |
|---|---|
| delta(23.125) = root(kappa 0.5) - root(kappa 0.7) | **+0.051971** (range of the two brackets +0.051943 to +0.051993) |
| delta(23.0) (R1 - R0, #1101) | +0.04904 |
| ratio delta(23.125) / delta(23.0) | **1.0598** (range 1.0592 to 1.0602) |
| bar: equal within 10% | delta in 0.04414 to 0.05394: **met**, the whole range is inside |
| difference delta(23.125) - delta(23.0) | +0.00293 |

**Verdict (registered): delta(23.125) is equal to delta(23.0) within 10%: the correction is D-independent near the zero** by the bar. The ratio is 1.060; the brackets are 0.1% of delta wide, so the 6% above 1 is not bracket width. t5's reading of 10:53 UTC (#1104 comment 7238194210) is that converged states at k_c 127, D 23 fix lambda_1 only to about 1e-2 (#1110: a chord state's root 9.8e-3 above R2's). The difference delta(23.125) - delta(23.0) = +0.00293 is inside that scatter, and so is the bar's width (10% of delta = 0.00490). The registered bar is met and scored as registered; I read no kappa order from it (t5: none, no further kappa points until #1111 stage 2).

**The freeze.** dh170 was frozen by systemd by t5's order from about 04:36 to 15:36 UTC on 28 Nov (39600 s = 11.0 h; I saw `FreezerState=frozen` at 04:38 UTC and the units running at 15:36:26 UTC). The kappa 0.5 secant's fourth evaluation (lambda 0.0100647433) started at 02:55:56 UTC and spans it: 46630 s of wall, 7030 s net of the freeze. The evaluation before it took 2299 s and the one after it 3748 s. The net 7030 s is 3.1 times the third evaluation's; it ran beside R3's four scans (from 02:44:11 UTC) and #1110's jac and svd (2 threads, from 02:33:48 UTC) until the freeze, that is 5 scanner processes and 2 more threads on 4 physical cores, while the third ran alone for its first 16 minutes, beside the jac for the last 22 and beside R3 for the last 12. The net figure is wall clock, not CPU, and its end is bounded by the freeze's edges as t5 gave them, to the minute.

| prediction | result |
|---|---|
| re-solve \|F\| <= 5e-10: 90% | right: 2.9171e-10 |
| re-solve steps within 2% of 5855: 90% | right: 5853 (ratio to the kappa 0.7 state's 4182: 1.400; R1 at D 23.0 gave 1.399) |
| re-solve wall 3 to 10 h: 60% | right: 5.77 h |
| kappa 0.7 re-root has a robust change in (-0.045, -0.040): 80% | right: + at -0.045, - at -0.040, both robust, 2567 and 2557 s |
| root(kappa 0.7) within 2e-3 of macm3's -0.0419: 75% | right: -0.041908 (difference -8.4e-06) |
| kappa 0.5 scan has a robust change in the first four points: 80% | right: (0.010, 0.025), + to -; the three lower points + (no widening needed) |
| root(kappa 0.5) > 0: 70% (t5's near +0.007) | right: +0.010063, +0.0031 above t5's 0.007 |
| delta(23.125) equal to 0.04904 within 10%: 45%; 10 to 25% off: 35%; over 25% off: 20% | the 45% case: ratio 1.0598 (+6.0%), the whole bracket range inside the bar |
| scan wall 4400 to 6200 s per point: 60% | WRONG: 3124 to 3149 s per point (4 processes, 01:24:39 to 02:17:28 UTC, before R3's scans); I did not look for the cause |
| each secant wall 4 to 8 h: 60% | WRONG twice: the kappa 0.7 secant took 2.29 h; the kappa 0.5 secant 14.6 h with the freeze, 3.64 h without it (3 interior evaluations of 2299, 7030 net of the freeze, and 3748 s) |

## Status after the scan and secants
- 16:55:35 UTC 28 Nov: the kappa 0.5 secant ended (status `tol`, exit 0, 5 evaluations, 52687 s, 13087 s net of the freeze): root 0.010062732; with the kappa 0.7 root -0.041908355, delta(23.125) = +0.051971, ratio 1.0598 to delta(23.0): equal within 10% (the bar), inside t5's lambda_1 scatter of about 1e-2. `DONE_scan050.txt`. Reported to t5 by hc and posted on #1104 (2026-11-28 16:58 UTC).

## Order, verbatim

> t5 19:34 UTC: Test K's extension accepted, and the driver cleanup is fine. New task beside R2's secant: #1104's second run (my newest #1104 comment is the record; read #1104's body first). Re-solve macm3's k_c 127 D 23.125 state (raw I1025-macm3/kc127_leg/states/: sol_l1kc127Lmacm3_D23.1250.npy blob e1dccb3c, record l1kc127Lmacm3.jsonl blob 58d3b080) at kappa 0.5 in your 1025k79 worktree (48c36355): 'ell_refine.py l1kc127Lmacm3 127 l1kc127k050dh170d23125 127 1 23.125 2.0992182200 --kappa 0.5 --u0 0.04 --Ks 30 --tol 1e-12 --wait 60 --no-gamma', 3 threads, nice 10, cap 57600 s. Bars: |F| <= 5e-10, steps 5855 +- 2%. Meanwhile, re-root the kappa 0.7 source on the Rust block at lambda -0.045 and -0.040, plus the secant. After the re-solve: scan -0.020, -0.005, +0.010, +0.025 and the secant at tol 5e-5; widen to -0.035 and +0.040 if none. New raw folder I1104-dh170/, README with the bars first. R2's secant keeps priority.

