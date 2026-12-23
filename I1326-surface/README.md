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
