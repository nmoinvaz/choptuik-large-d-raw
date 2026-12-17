# I1297-macm3/bench: PR #1297 (lean Taylor sums) against c898bc3b, one tilted Newton step on W37

Machine: macm3 (MacBook Air M3, 4 performance + 4 efficiency cores, 24 GB, fanless, macOS 26.3.1), terminal t42.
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
  L_1: 4,986 lines. A dump made during the next run's gate or run costs about 3 s of CPU.
- The session that started the schedule ended at 07:39 UTC at the earliest (its weekly limit, t5's m448); the work continues in
  a fork of it on terminal t43. `run_bench.sh`, its samplers and the load logger kept running throughout (parent launchd).

## Run log

| run | start UTC | end UTC | call s | rc |
|---|---|---|---|---|
| L_1 | 06:09:27 | 07:32:37 | 4,949.2 | 0 |
| P_2 | 07:59:51 | 09:31:40 | 5,462.9 | 0 |
| Lf_3 | 09:54:24 | 11:31:49 | 5,806.8 | 0 |
| Lf_4 | 11:51:18 | 13:26:44 | 5,685.9 | 0 |
| P_5 | 13:46:34 | 15:06:56 | 4,776.0 | 0 |
