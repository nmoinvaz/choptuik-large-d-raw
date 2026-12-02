# I1149-macm3: main's hp against the kernel before #1143 at low D (bits and timing at D 6.75 M 64), and the new point D 6.875 at M 48, 64 and 80

Machine: macm3 (MacBook Air M3, 8 cores, 24 GB, no fan), t5d.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1149

## Builds

| build | code | kernel (`hpkernel._hpkernel.__file__`, built UTC) | Python |
|---|---|---|---|
| old | `8179068d` (2026-11-20, before #1143), worktree `~/Source/choptuik-large-d-1058b` | `~/Source/venv-macm3-1058b/lib/python3.14/site-packages/hpkernel/_hpkernel.cpython-314-darwin.so` (2026-11-20 20:53) | 3.14.3 |
| new | `79ced89b` (main, 2026-12-02), worktree `~/Source/i1149/main` | `~/Source/i1145/site/hpkernel/_hpkernel.cpython-313-darwin.so` (2026-12-02 09:24, built at `785a06e0`, whose hp sources equal `79ced89b`'s), multidouble's package `~/Source/i1145/site_md6` | 3.13.3 |

`relayout.py` is the same file at both commits. Every run: `--threads 4`, `OPENBLAS_NUM_THREADS=1`, `HP_TEAM=1` (it acts
only on form S's horizon series, so it is inert here), nice 10.

## Runs

- `job.sh`: the stored point D 6.75 at M 64 remade from its start state (`T79-win/down_D6.7500.npz`) by
  `relayout.py IN OUT --M 64 --kc 60 --ks 100 --threads 4`: old once, new twice (round 1). Then the bit check and its
  control, then the new point by `lowD_dd.py` (command in `job.sh`).
- `job2.sh`: after a 120 s rest, the same relayout old, new, new, old (round 2, ABBA, which cancels a linear drift such
  as heating), then the bit check of all five runs.
- `job3.sh`: round 2's steps drifted from 14.75 s (old2) to 24.85 s (old3) within the old build, so round 3 rests 300 s
  before each run and alternates new, old, new, old, new, old. It logs the load and `pmset -g therm` before each run,
  then checks the bits of all six runs against job.sh's old. Round 3 is the timing of record.
- `exits.txt`: every exit code with its time and the load.

## Bit identity

`bitcmp.py` compares zh and zl as raw 64-bit words.

- `bitcmp.txt` (exit 0): old, new1 and new2 are equal bit for bit. Δ = 2.880643567706022 − 1.116550493876467e-16,
  |F| 5.42e-31 (11 × 2⁻¹⁰⁴).
- `bitcmp2.txt` (round 2, `--noref`, exit 0): old2, new3, new4 and old3 are each equal bit for bit to old.
- `bitcmp3.txt` (round 3, `--noref`): equal bit for bit to old, all six runs (exit 0).
- `bitcmp_mutate.txt` (control: one flipped bit, exit 1): fired.
- The stored Windows state (`I775-win/m64_D6.7500.npz`, the `delta_all.csv` row) is not equal: zh is equal, every zl
  word differs, max |dz| 2.56e-23, and Δ differs by +1.3e-28. Old and new agree with each other on macm3, so the
  difference is between machines, not between kernels. The plan is computed at run time with libm `pow`, which differs
  between macOS and Windows (AGENTS.md), and it is not stored in the npz, so "the same plan" could not be held on
  macm3. A rerun of both builds on Windows would test the stored bits directly.

## Timing

`timing.py` reads the line timestamps (ms) of `<tag>_m64_D6.7500.log`. Signed % is (new − old)/old, so a negative
value is a gain.

| run | setup s | dn 0 s | dn 1 s | dn 2 s | dn 3 s | dn 4 s | mean step s | wall s |
|---|---|---|---|---|---|---|---|---|
| old | 0.38 | 14.29 | 15.17 | 15.67 | 16.07 | 16.51 | 15.54 | 78.10 |
| new1 | 0.31 | 17.63 | 17.26 | 17.37 | 17.58 | 17.50 | 17.47 | 87.68 |
| new2 | 0.30 | 17.88 | 17.65 | 17.71 | 17.92 | 17.85 | 17.80 | 89.35 |
| old2 | 0.31 | 14.75 | 15.83 | 16.40 | 19.58 | 17.39 | 16.79 | 84.27 |
| new3 | 0.27 | 18.32 | 18.60 | 19.50 | 23.09 | 24.08 | 20.72 | 103.88 |
| new4 | 0.28 | 24.02 | 24.88 | 22.21 | 22.30 | 22.63 | 23.21 | 116.34 |
| old3 | 0.28 | 22.94 | 24.85 | 22.85 | 22.65 | 22.73 | 23.20 | 116.32 |
| r3new1 | 0.26 | 14.69 | 15.81 | 16.35 | 16.66 | 17.48 | 16.20 | 81.27 |
| r3old1 | 0.27 | 14.50 | 15.52 | 16.12 | 16.45 | 17.15 | 15.95 | 80.03 |
| r3new2 | 0.26 | 15.21 | 15.91 | 16.19 | 16.50 | 17.68 | 16.30 | 81.76 |
| r3old2 | 0.27 | 14.53 | 15.37 | 15.99 | 16.26 | 16.85 | 15.80 | 79.29 |
| r3new3 | 0.26 | 14.62 | 18.39 | 16.14 | 16.90 | 17.32 | 16.67 | 83.64 |
| r3old3 | 0.27 | 14.95 | 15.50 | 16.12 | 16.48 | 17.27 | 16.06 | 80.61 |

Round 1 (old, new1, new2):
  mean step: old 15.541 s, new 17.469 and 17.805 s; new vs old +13.5%, noise 2.2%, 2x noise 4.3%: new slower
  wall: old 78.104 s, new 87.677 and 89.346 s; new vs old +13.3%, noise 2.1%, 2x noise 4.3%: new slower

Round 2 (ABBA: old2, new3, new4, old3):
  mean step: old 16.789 and 23.204 s, new 20.717 and 23.206 s; new vs old +9.8%, noise (larger same-build spread) 32.1%: no measurable change
  wall: old 84.272 and 116.322 s, new 103.879 and 116.336 s; new vs old +9.8%, noise (larger same-build spread) 32.0%: no measurable change

Rounds 1 and 2, mean step: old 15.541 to 23.204 s (3 runs), new 17.469 to 23.206 s (4 runs)

Round 3 (new, old alternating, 300 s rest before each), the round of record:
  mean step: old 15.948, 15.799, 16.063 s; new 16.199, 16.296, 16.673 s; means 15.937 and 16.389 s; new vs old +2.8%, noise (larger same-build range / old mean) 3.0%, 2x noise 5.9%: no measurable change
    adjacent pairs (new_k vs old_k): +1.6%, +3.1%, +3.8%
  wall: old 80.028, 79.290, 80.609 s; new 81.273, 81.763, 83.645 s; means 79.976 and 82.227 s; new vs old +2.8%, noise (larger same-build range / old mean) 3.0%, 2x noise 5.9%: no measurable change
    adjacent pairs (new_k vs old_k): +1.6%, +3.1%, +3.8%

**Verdict (round 3, the round of record): no measurable change.** The new kernel is +2.8% on the mean Newton step and
on the whole solve, against a same-build noise of 3.0% (2× noise 5.9%). In each of the three adjacent pairs the new run
is the slower one (+1.6%, +3.1%, +3.8% on the mean step), so the sign is consistent, but the gain rule is on the size.
Rounds 1 and 2 are not comparable: round 1 ran the new builds after the old one (+13.5%), and round 2 drifted by 32%
within one build. Old and new also differ in Python (3.14.3 against 3.13.3) and in the multidouble package, so this
timing is of the two installations, not of the kernel alone.

## The new point D 6.875

`d6875.py d6875.jsonl delta_all.csv` (records in `d6875.jsonl`, states `i1149_D6.8750_M{48,64,80}.npz`):

| M | Delta (hi + lo) | change from the previous M | abs F | abs F / 2^-104 | its | tail_c | tail_h | dDelta_est | seconds | peak MB |
|---|---|---|---|---|---|---|---|---|---|---|
| 48 | 2.8614091721268520681461956361 |  | 5.423e-31 | 11.000 | 5 | 2.2e-63 | 8.9e-41 | -2.3e-29 | 33.7 | 205.1 |
| 64 | 2.8614091721268521171940174298 | +4.905e-17 | 6.602e-31 | 13.391 | 5 | 6.8e-56 | 2.4e-38 | +9.9e-29 | 100.8 | 330.2 |
| 80 | 2.8614091721268521171944375402 | +4.201e-22 | 1.408e-30 | 28.566 | 6 | 2.3e-50 | 2.7e-37 | +6.0e-29 | 227.7 | 504.7 |

changes 4.905e-17 (M 64 - 48) and 4.201e-22 (M 80 - 64), ratio 1.167e+05
interpolant of the stored rows at D [6.25, 6.5, 6.75, 7.0, 7.25, 7.5]: 2.8614091552119886, M 80 minus it +1.69e-08

|F| is a whole multiple of 2⁻¹⁰⁴ at M 48 (11, the same float as D 6.75's), so the residual is at the rounding floor.
The change in Δ from M 64 to M 80 is an estimator of M 64's error, not a bound. The row goes into the table only
through t5.
