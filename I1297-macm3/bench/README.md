# I1297-macm3/bench: PR #1297 (lean Taylor sums) against c898bc3b, one tilted Newton step on W37

Machine: macm3 (MacBook Air M3, 4 performance + 4 efficiency cores, 24 GB, fanless, macOS 26.3.1), terminal t42, then t43 (see Slips).
Task: https://github.com/nmoinvaz/choptuik-large-d/pull/1297 (t5's m425, 2026-12-17). Same state and command as the #1295 A/B
(`I1295-macm3/ab_37da2258`), so the numbers sit beside it.

Forms (t5):

| name | kernel | how it runs |
|---|---|---|
| L | PR head bfc3be1e, `~/Source/ab-lean`, venv `~/Source/venv-ab-lean` | lean is the default |
| Lf | the L build | `HP_COLS_FORM=fieldtilt` (main's dispatch, the older column form; the same bits by the cols tests) |
| P | c898bc3b, the A/B's `~/Source/ab-pre` build, venv `~/Source/venv-ab-pre` | run from `~/Source/ab-lean/hp` with its own venv (bench_step gives a kernel whose `set_tilt` takes no grid its chart, so no oldshim) |

Order: L_1, P_2, Lf_3, Lf_4, P_5, L_6, each from a cool start. Bars (fixed by t5 before the runs):
(1) validity: each form's two calls within 2% of each other, else INCONCLUSIVE and the table is reported;
(2) merge bar (revised by t5's m427, replacing m425's mean(L) <= 1.02 x mean(P), which would have read the crate changes since c898bc3b with the lean change): on L against Lf, mean(L) <= 0.97 x mean(Lf); mean(L) above mean(Lf) is a no-merge verdict; between, INCONCLUSIVE and t5 decides;
(5) L against P is reported, not judged, and named "lean plus every crate and hp change since c898bc3b" (P: multishoot 8.0.0, multisolver 0.7.0, multidouble 8.0.0; L: 10.1.1, 0.9.1, 10.3.0);
(3) stop: after Lf_3, if L_1 > 1.10 x Lf_3, stop and report;
(4) bits, each compare with its control: L_1 = L_6, Lf_3 = Lf_4, P_2 = P_5, L_1 = Lf_3 (a difference is a defect); L against P differs.
forecast.md was written before L_1.

## Before the runs

- Build of L: bfc3be1e (`git -C ~/Source/ab-lean rev-parse HEAD`), exit 0, 11.1 min, peak sampled tree RSS 9.0 GB (`build_lean.log`).
  Crates: multishoot 10.1.1, multisolver 0.9.1, multidouble 10.3.0. P (c898bc3b) is on multishoot 8.0.0, multisolver 0.7.0,
  multidouble 8.0.0, so L against P is lean plus every crate and hp change since c898bc3b (forecast.md, revision 1).
- Is `HP_COLS_FORM=fieldtilt` read? The step's json records only the environment string, so `precheck_form.sh` runs a step of the L
  build for 150 s and takes 5 s of stack samples (`sample`) of the Python process, once with the variable and once without
  (`precheck.log`, `sample_precheck_*.txt`; a first try sampled `caffeinate` by a pid slip and was discarded).
  Without it the hot Taylor-sum function is `taylor_coeffs_lean` (1,033 stack lines, no `taylor_coeffs_cols`). With
  `fieldtilt` it is `taylor_coeffs_cols` (8,720 lines, no `_lean`). Seen: the variable is read and changes the plain-segment form.
  Not seen: the tilted segment's function (`taylor_coeffs_tilted` against `taylor_coeffs_tilted_lean`) did not occur in these two
  samples; it takes the same once-per-process `cols_form()`. Each run takes the same 5 s sample 10 min in (`sample_<run>.txt`).

## Slips and handover (disclosed as they happened)

- The first cool-start gate asked for 12 min of CPU below 15% (`wait-arriba cpu`). macOS daemons (`suggestd`, `mobileassetd`) keep this
  machine near 20% busy at rest (load about 2), so no run started from 02:57 to 05:57 UTC (`run_bench.log`: "stop: L_1 found no 12 min").
  The gate now asks for 12 min below 40% (a 6-thread run is above 70%), the Thermal Budget at its cap (no log line in the last 2 min),
  the battery at 10% or more and no other job. The first run, L_1, started 12 min after it was armed (06:09:27 UTC, `gate.log`).
- `run_bench.sh`'s own dump of each run's Thermal Budget window wrote an empty file: its `date '+fmt' -v-20M` is refused by BSD
  date, so `log show` got no window. The script is running, so it is not edited; `dump_thermal.sh RUN` redoes each dump after the
  run has ended, with the same window (20 min before the start to 1 min after the end, local time) and writes `thermal_RUN.txt.gz`.
  Budget lines: L_1 4,986, P_2 6,122, Lf_3 6,398, Lf_4 6,393, P_5 5,427, L_6 5,147. Each dump costs about 3 s of CPU, and was made
  after a run's end, in the next run's gate.
- The session that started the schedule ended at 07:39 UTC at the earliest (its weekly limit, t5's m448); the work continued in
  a fork of it on terminal t43. `run_bench.sh`, its samplers and the load logger kept running throughout (parent launchd).
  My first post to t5 said the session moved at 07:39 UTC; I did not know that time (07:39 is when t5 saw `run_bench.sh`), and
  corrected it in the next post.
- My `wait-arriba log` waiters poll `run_bench.log` once a second. `load_top.log` records the top 6 processes only in minutes with
  load above 9, and shows a waiter at 2.4% to 4.8% of one core in 9 of the 78 samples taken during runs (P_2 1 of 13, Lf_3 6 of 33, Lf_4 1 of 18,
  L_6 1 of 7, L_1 0 of 5, P_5 0 of 2). My post after Lf_3 said "about 4% of one core in each run"; the log shows it only in
  those minutes, so that was wider than the evidence. Whether a waiter was armed during all of L_1 is not checked here.
- Unexplained load in Lf_3: from 11:13 UTC `codesign` (to 11.1% of a core) and `mediaanalysisd` (to 11.3%) appear in the top 6 and
  the load reaches 32 (`load_top.log`); `logd` appears at 11:27 and 11:28 (7.4% and 12.4%). Not found: which process of mine, if
  any, queried the log then. `suggestd` is in the top 6 in 50 of the 78 samples taken during runs, to 99.4% of a core, and in every run.

## Run log

| run | start UTC | end UTC | call s | rc |
|---|---|---|---|---|
| L_1 | 06:09:27 | 07:32:37 | 4,949.2 | 0 |
| P_2 | 07:59:51 | 09:31:40 | 5,462.9 | 0 |
| Lf_3 | 09:54:24 | 11:31:49 | 5,806.8 | 0 |
| Lf_4 | 11:51:18 | 13:26:44 | 5,685.9 | 0 |
| P_5 | 13:46:34 | 15:06:56 | 4,776.0 | 0 |
| L_6 | 15:27:35 | 16:44:32 | 4,576.9 | 0 |

First start to last end: 10.58 h (06:09:27 to 16:44:32 UTC). Gate waits before a run: 12.0 (L_1, from the restart at 05:57:26), 27.2, 22.7,
19.5, 19.8 and 20.6 min (`gate.log`, `run_bench.log`).

## Result

Numbers: `bench_table.md` (`python3 -I bench_table.py` from this folder). Status: numerical evidence, one pair of runs per form; the
only noise estimate is the spread inside a form. All six runs exit 0. Bars as t5 wrote them (m427, m461):

| bar | result |
|---|---|
| (1) validity, each pair within 2% | fails for all three: L 4,949.2 and 4,576.9 s (8.13%), Lf 5,806.8 and 5,685.9 s (2.13%), P 5,462.9 and 4,776.0 s (14.38%), as max / min - 1 |
| (2) merge bar, mean(L) <= 0.97 mean(Lf) | INCONCLUSIVE by bar (1), whatever the means give |
| (3) stop after Lf_3 | not met: L_1 / Lf_3 = 0.8523 |
| (4) bits | L_1 = L_6, Lf_3 = Lf_4, P_2 = P_5, L_1 = Lf_3: the same bits, each with its one-ulp control firing |
| (5) L against P, reported, not judged | lean plus every crate and hp change since c898bc3b: mean(L)/mean(P) - 1 = -7.0% in time, -11.8% in instructions, -3.1% in cycles; the P pair differs by 14.4%, so this line has no weight either way |

Observations (not a verdict; t5's m461):

- mean(L) 4,763.0 s, mean(Lf) 5,746.4 s: the difference is -983.3 s (-17.1% of mean(Lf)). It is 8.1 times the Lf spread (120.9 s), 2.6
  times the L spread (372.3 s) and 1.4 times the P spread (686.9 s). The P pair ran identical bits and instruction counts
  (spread 0.004%) and still differs by 14.4% in time, 13.0% in cycles.
- Per pair, the first call was slower than the second in all three (L 4,949.2 then 4,576.9; P 5,462.9 then 4,776.0; Lf 5,806.8
  then 5,685.9). The order L, P, Lf, Lf, P, L puts Lf in the two middle slots, so a form effect and a time-of-day effect are not separated.
  The six starts fall from 22:09 to 07:27 local.
- Cycles per user-second (the table's GHz) is 1.795 for L_1 and 1.987 for L_6, with the same instructions (spread 0.006%) and cycles
  within 2.4%: the L pair differs by clock; the P pair differs by cycles (IPC 2.587 and 2.948). Cause not determined.
- Instructions: L 1.342e14, Lf 1.297e14, P 1.521e14 (L +3.5% over Lf, -11.8% against P); IPC L 2.508, Lf 2.075, P 2.756. The
  lean form executes more instructions than main's column form and spends fewer cycles on them (-14.4%), a better IPC (+20.9%).
- Load beside each call (median / mean / max, share of minutes above 9): L_1 7.96 / 7.99 / 12.0, 7%; P_2 8.21 / 8.37 / 14.7, 16%;
  Lf_3 8.46 / 11.04 / 33.5, 36%; Lf_4 8.23 / 8.44 / 17.1, 19%; P_5 7.88 / 7.79 / 9.5, 2%; L_6 7.93 / 8.00 / 13.4, 6%.
  The slowest run (Lf_3) has the highest load and the fastest (L_6) a low one; P_5, with the lowest load, is the second fastest.
- The forms' output F after the step is the same in L and Lf (4.169e-28) and in both P (8.010e-28).
- L_1 against the A/B's post_2 (37da2258, older crates) differs in 29,441 entries of dh and dl (informational); P_2 equals the A/B's
  pre_1, so this P build reproduces the A/B's bits.

Forecast (forecast.md, both revisions) against the runs:

| row | forecast | observed |
|---|---|---|
| stop bar not met, bits of the three same-kernel compares, L_1 = Lf_3, L_1 against P_2 differing, P_2 = pre_1 | as written | as written |
| L_1 against post_2 the same bits | P 0.5, then 0.2 | differs |
| validity, all three pairs within 2% | P 0.35, then 0.3 | fails for all three |
| L against Lf in time | -12%, then -10% (-20% to -1%); merge bar met P 0.8 | -17.1% on means, inside both ranges and below both points; the bar is INCONCLUSIVE by (1) |
| L against P in time | -6% (-15% to +4%), then +11% (-12% to +40%) | -7.0%, inside both ranges |
| Lf against P in time | +7% (-1% to +15%), then +22% (0 to +50%) | +12.2%, inside both ranges |
| call s, P | 5,650 (5,000 to 6,100) | 5,462.9 inside; 4,776.0 below |
| call s, Lf | 6,050 (5,400 to 6,700), then 6,900 (5,800 to 8,500) | 5,806.8 and 5,685.9: inside the first; 5,806.8 at the edge and 5,685.9 below the second |
| call s, L | 5,300 (4,500 to 5,900), then 6,300 (5,000 to 8,000) | 4,949.2 and 4,576.9: inside the first, below the second |
| F after, L and Lf | 1.563e-27, equal to each other | 4.169e-28, equal to each other |
| IPC, P / Lf / L | 2.5 / 2.0 / 2.4 (2.3 to 2.7 / 1.8 to 2.3 / 2.0 to 2.7) | P 2.587 and 2.948 (the second outside), Lf 2.059 and 2.091, L 2.539 and 2.478 |
| max resident, L and Lf | 1.85 (1.7 to 2.0), then 2.5 (1.9 to 4.0) | 1.89 GB: inside the first, just below the second |
| share of minutes above 9 | 40% (15% to 70%) | 2% to 36%; L_1, P_5 and L_6 below the range |
| Thermal Budget +120 s, median in run | 7,000 to 14,000; 6,700 to 7,400 | Lf_3 and Lf_4 above 14,000 at +120 s; the median above 7,400 in Lf_3, Lf_4, P_5 and L_6 |
| build of L, wall and peak tree RSS | 9 min (6 to 20); 8.4 GB (7 to 10) | 11.1 min; 8.98 GB |
| schedule, first run to last | 10.8 h (9.5 to 12.5) | 10.58 h |

## Handover

Nothing is running. The live folder is `~/Source/choptuik-large-d-raw/I1297-macm3/bench`; the pushes go through
`~/Source/choptuik-large-d-raw-push`. `make_index.py --check` fails on another folder (`I413-dh170` has no `README.md`), not on this one.
