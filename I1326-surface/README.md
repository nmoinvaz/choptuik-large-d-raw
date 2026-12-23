# I1326-surface: the second echoing solution at D = 2,000, on the Surface laptop

Machine: surface-laptop-4 (i7-1185G7, 4 cores / 8 threads, 32 GB, Windows 11), 6 threads, below-normal priority.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: choptuik-large-d at b56179ca; hpkernel built on this machine (hp/build.sh, fat LTO, CARGO_BUILD_JOBS=4, avx512).

The inputs (second.sh, seeds/, states/, inputs/, the scripts and win2's D = 1,291 logs) came from t5 as up.tgz.

- `second_D1291/`: the held solve at D = 1,291 from win2's seed, the known point (`HELD_ONLY=1`).
- `second_D2000/`: the run at D = 2,000, `second.sh second 2000 230 6 20 1.50446 1.50447` through `run.sh`.
- `known_point.py`: D = 1,291's held Delta against win2's (`known_point.log`; `--mutate=start` must fail).
- `summary.py second_D2000`: the table below (`summary.txt`).
- `verdict_controls.sh`: `verdict.py`'s two rows each made to fail (`verdict_controls.log`).
- `forecast.md`: the forecasts, written before the runs, and their scores.

## Result

VERDICT second D 2000: PASS. Delta = 1.5044639945576891841 (to 20 digits), full residual 7.13e-68.

```
stage                         Delta       change  target |F|  Jac outers    min
held      1.50446399455345171225512            -           -    -      -    6.8
h5        1.50446399455668178231739     3.23e-12    4.50e-42   qd      3   33.8
h7        1.50446399455725902858798     5.77e-13    1.39e-43   qd      3   33.1
h9        1.50446399455726886469965     9.84e-15    1.37e-41   qq      2   20.8
h11       1.50446399455719001968641    -7.88e-14    2.29e-44   qq      2   21.7
h13       1.50446399455768918409995     4.99e-13    7.13e-68   qq      3   51.3
```

The digits are those of the discrete system at M = 32: `second_D2000/jump/jump.log`'s discretization line reports
theta's top harmonic at 1.6e-16 relative, over its 1e-25 bar, and its effect on Delta was not measured.

## Part A: the real rates at D = 2,000

`A_rates/`: `A.sh` runs `hp/second_rates.py` of choptuik-large-d's branch `wip/i1326-rates` (e55e57fc, unchanged) on
`second_D2000/rls13`'s state, 6 rayon threads. Control first, on win2's D = 1,291 state (`win2_D1291_h13.npz`).

- Control: the root is 6.8e-9 from 1.99956365595177 (bar 1e-6), exit 0 (`control.log`; the secant used all 14
  determinants, its last step 1.3e-8). `--mutate=slave --it_max=6` exits 1 (`mutate_slave.log`).
- Gauge rate 0.99329347175108 (`gauge.log`). Exact rate 0: det M's zero at +2.9e-7 in double-double (`dd_roots.log`).
- The growth rate: 1.9997343669546625 in double-double. In quad-double det M is - at root - 1e-4 and + at root + 1e-4,
  and the two put it at 1.99973428 (an interpolation, not a bound; `rates_table.csv`).
- One quad-double sign each at 3.4, 6.7 and 11.1: all +1 (`scan_table.csv`). A real scan sees neither complex pairs nor
  double roots, and one sign per point does not see a pair of zeros between two points.

## Part B: harmonics above 13 at D = 2,000

`B_tail/`: the h13 state resampled to 48 time samples (`resample_m.py`), then harmonics 13, 15, 17 and 19 released
with the od residual (`B.sh`, I1326-win2's `tail.sh` without 21), 6 rayon threads. `tail_summary.py` reads `rls.log`;
its output, `tail_summary.txt`, also has it on win2's D = 1,291 log.

| step | Delta after it | change | time |
|---|---|---|---|
| M 32 state | 1.504463994557689184099945 | | |
| h13 at M 48 | 1.504463994557689184774293 | +6.7e-19 | 73 min |
| h15 | 1.504463994557713702169309 | +2.45e-14 | 147 min |
| h17 | 1.504463994557712604354167 | -1.10e-15 | 89 min |

- Delta(D = 2,000) = 1.504463994557712604. What is left out is of the size of h17's change, 1.1e-15 (an estimate from
  the last step, not a bound).
- Harmonic 19 was stopped during its first Jacobian, on the coordinator's order. At D = 1,291 it moved Delta by -3e-18.
- Harmonics 13 to 17 move Delta by +2.34e-14 in all, so job 1's 8.7e-12 from the forecast is the extrapolation's.
- Pilot (`pilot.log`): residual 20 s, qq Jacobian and solve 788 s, peak private memory 13.05 GB.
