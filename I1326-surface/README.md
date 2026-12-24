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

## Part C: the same tail at smaller D

`C_tail/`: `C_all.sh` runs `C.sh D` for each point: win2's h13 state at M 32 resampled to M 48, then harmonics 13, 15
and 17 released by B.sh's recipe, and 19 when h17 moves Delta by more than 1e-14. `cpoint.py` has the checks and the
table; `--mutate=order|resid|row|moved` makes each check fail.

D 360, 519 and 300 are finished (`python cpoint.py table D360 D519 D300`; checks and their mutations in
`controls.log`):

| D | M 32 with h13 | M 48 after h13 | change | after h15 | change | after h17 | change | minutes |
|---|---|---|---|---|---|---|---|---|
| 360 | 1.542701599615321113679931 | 1.542701599615321213248493 | +9.96e-17 | 1.542701599615209280921443 | -1.12e-13 | 1.542701599615200906820159 | -8.37e-15 | 90 |
| 519 | 1.528455446069680485066035 | 1.528455446069680479636433 | -5.43e-18 | 1.528455446069658655813557 | -2.18e-14 | 1.528455446069654533556934 | -4.12e-15 | 130 |
| 300 | 1.551978070707519733324606 | 1.551978070707519735304361 | +1.98e-18 | 1.551978070707312669016381 | -2.07e-13 | 1.551978070707302613591283 | -1.01e-14 | 111 |

D 300's h17 change is just above 1e-14, so h19 ran: Delta 1.551978070707302490153801, change -1.23e-16. At all three,
h17 moves Delta by less than h15 and every final residual is at most 5.4e-48. The M 48 column after h13 shows what 48
samples alone change. About 25 of D 519's minutes the process was suspended by another program. D 300 ran in two parts:
the first was stopped at the limit of 2 GiB free on C: (`D300_disk/`), the second started from its saved h13 step
(`D300/`, `rls0.log` is the first part's log).

**D 747 at M 48 is not finished**, and D 896 was not run.

| D 747 harmonic | state | Delta |
|---|---|---|
| M 32 with h13 | | 1.518583293874149772490828 |
| h13 at M 48 | **not released**: one outer step accepted, at \|F\| 2.7e-24 | 1.518583293874154550672414 |
| h15 | **not released**: \|F\| stalls at 5e-25, a cut of 5.4x | |

No error is quoted for h15 or for this Delta. In `D747/rls.log` the inner solve ends near 5e-25 at every step length
tried: h13's second outer step (1 to 1/32) and h15's first (1 and 1/2). win2's h13 solve of the M 32 system reached
6.9e-41. The rerun from h13's state with `--tol 1e-44` (`D747/rls_resume1.log`, every Newton step printed) does the
same: the inner steps cut |F| from 1.2e-12 to 5.6e-23 to 5.0e-25, and the third is refused at every length. It was
stopped after that trial. The floor is far above both tolerances.

D 360's h17 took two runs:

1. `--tol 1e-48` (`D360/rls.log`, `check_first.log`): h17 not released. The full step's inner solve ended at 1.7e-45,
   above the tolerance, so a quarter step was taken. The Delta floor rule then read the three quarters still pending as
   a floor.
2. From h17's saved state with `--tol 1e-44` (`D360/rls_resume1.log`): the full step is accepted and h17 released, final
   |F| 8.4e-56. `C.sh` now does this by itself for a harmonic that took a step and was not released.

The control from a moved start runs harmonic 13 only and passes within 1e-15 of D 360's Delta after it.
**It passes:** the two differ by 9.83e-28 (`D360_moved/same.log`).

| folder | start | settle | outcome |
|---|---|---|---|
| `D360_moved_noise/` | every sample moved by a random +-1e-10 | none | \|F\| 1.17e9, no step accepted |
| `D360_moved_cap10/` | Delta + 1e-10 | `--settle 1`, 10 steps at most | not converged, \|F\| 7.6e-23 |
| `D360_moved_cap34/` | Delta + 1e-10 | `--settle 1 --it_in 30` | stopped in step 5 |
| `D360_moved_ten/` | Delta + 1e-10 | `settle_full.py`, 10 steps at most | stopped in step 8, the cap too low |
| `D360_moved/` | Delta + 1e-10 | `settle_full.py`, 30 steps at most | 13 steps, \|F\| 1.4e-64, h13 released |

The noise of the first try lands in the top harmonics and says nothing about the solution. With Delta alone moved,
Newton is on the solution family after three steps, where Delta is barely held. The line search makes max |F| fall at
every step and cuts the next step to 1/64: Delta then moved 3.9e-14 a step with 5.2e-12 to go. `settle_full.py` takes
full steps with the same held system and quad-double step. |F| rises to about 1e-20 on a slide along the family and
falls back on the next step. `verbose.py` prints every Newton step of the release.

`D360_moved_restarted/` and `D300_aborted/` are starts stopped within minutes to change the queue. In `D360/run.log` and
`D519/run.log` the line `release rc 0` does not give the release's exit code: `C.sh` read it after another command. The
check reads the release's records, not that line.

### D 747: the command

Code: choptuik-large-d at 4a3dc682 (branch `wip/i1326-up`), hpkernel built by `hp/build.sh`. Run from `hp/`, with `RAW`
the raw-data clone and `OUT` a new folder inside one of its task folders.

```sh
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export RAYON_NUM_THREADS=6 PYTHONUTF8=1 PYTHONPATH="$PWD"
FLAGS="--kmax 21 --jac_by 13:qq,15:qq,17:qq,19:qq --res od --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads 6 --outer 8 --inner_chord 0 --commit 4a3dc682"

# D 747, from win2's h13 state at M 32
mkdir -p $OUT/D747
python -u $RAW/I1326-surface/B_tail/resample_m.py $RAW/I1326-win2/walk2_second/D747/release_ls_h13_D747.0000.npz $OUT/D747/h13_M48.npz 48
python -u form_s.py release_ls $OUT/D747/h13_M48.npz $OUT/D747/rel --harm 13,15,17 $FLAGS
```

A harmonic that took a step and was not released is run again from `release_ls_h<k>_D<D>.0000.npz` with `--tol 1e-44`,
for k and the ones above it.

