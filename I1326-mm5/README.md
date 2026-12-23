# I1326-mm5: the third and fourth echoing solutions, at D = infinity and at finite D

Machine: mm5 (Mac, M5 Pro), from 2026-12-22.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `zeros7/`: the third and fourth zeros of the selection rule at M = 7 and the finished count at M = 3
  (`solver/inner_stokes/third_zero.py`, notes/HARMONY.md "A third zero?"). `z1/` and `z2/` hold the tunes and solves of the
  two zeros, `final/full/` the count's grids and points, `final/strip1/` the first strip, `REPORT.md` every command.
  The record paths inside the files are those of the machine.
- `third/`: the solves at finite D, added by their own run.

## third/: the solves at D 1291 and the walk down

Code: branch wip/i1326-third-solve (from wip/i1326-third-seed, `hp/second_seed.py inputs --zero=`).

`third/` holds the runs. `inputs/`: the M = 7 slope records at each zero and the D = infinity data made from them.
`seeds/`: form-S starts at D 1291. `layout/`: the stored M = 32 state at D 1291 that gives the nodes (I1326-win2
known_D1291/jump). `second.sh`, `verdict.py`, `variant_state.py`: copies of I1326-win2's.

## Bars, written 2026-12-23 09:04 UTC, before any solve

- Slopes: at each zero the runs at radius 0.10 and 0.12 give the same Delta_1 to 1e-6.
- Control (`control_D1291/`: the second solution through the same route): Delta = 1.509092157644954039179862846
  within 1e-20, full residual (kfreeze 13) at most 1e-48, and the held Delta misses that bar.
- Z1, Z2 (`z1_D1291/`, `z2_D1291/`), counted only if the control passes: full residual at most 1e-48 after harmonic 13,
  Delta inside the forecast sent to t5 before the solve, A = sqrt(D - 2) |first harmonic of p1| within 1% of its own
  zero's and more than 5% from every other solution's A, and the held Delta more than 1e-20 from the final one.
