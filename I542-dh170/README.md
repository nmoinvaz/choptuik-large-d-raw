# I542-dh170: null vectors of the D 54-61 extra mode-matrix zeros: instrument, controls, pilot stopped at P1

Machine: dh170-fedora (i7-7700, 8 threads, Fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/542

Written by t5d on 2026-12-02. Plan: issue #542, comment 7358244417, approved by t5; amendment posted after this commit.

## State

- Step 0 (build, `modecount_check`) is done: `step0/`, 54 min 44 s. Its `--mutate=dmat` control exits 1 as it must.
- Pilot of the null-vector test, D 55.0351, M 48, kf 23, stopped at the phys control (P1 failed, exit 2):
  `pilot_D55.log`, `pilot_D55/mode_zeros.csv`. Steps 3 and 4 of the plan were not started.
- `diag/` holds the diagnosis of that stop (`diag_gap_phys.log`, `diag_junk.log`, `diag_proj.log` and their scripts).
  Its reading is a hypothesis, not shown: the weak-ladder junk of the matrix sits below the matrix's own accuracy.
- By t5's order (2026-12-02) the inverse-iteration route is recorded as failed at P1. The next test was Beyn's residue
  vector on the three controls. It stopped at a planted-truth pre-check, before any control ran: in double-double the
  contour sum of the real matrix is rounding noise, 1e25 times the signal, with no noise added (`beyn/`). The controls
  (lambda_phys, lambda_g, 0) were not run on real contours.

## Pre-declared

- Verdict bars (fixed in the plan, not moved): resolved = m1, m2, r(64) each at most 10x the controls' largest;
  artifact = any of them at least 100x the controls' largest; undetermined in between. Floor 1e-12.
- The `_blk` (block-scaled) and `_phys` (unscaled) variants of m1, m2, k* and the verdicts are secondary. They were
  declared before the data. The verdict of record is the posted one (Ruiz-scaled unknowns).
- Instrument v3 (`code/inst542dd.py` with `code/inst542.py`). Stage A, `locate`: a global phase fit of the determinant's
  pole-times-exponential form (complex Levenberg-Marquardt on the centre and an 8-point ring), then a local secant on
  ln det with hp's `mode_det` at a double-double lambda. Stage B: exact double-double matrix, inverse iteration
  (`multidouble.dd_solve`) from two random starts. Gates: sigma_true below 1e-18, two-start 1 - |cos| below 1e-6, the
  control within 1e-3 of its known lambda. The float64 smallest-singular-triplet Newton of the plan is kept as a control
  that must fail. The Taylor model of the matrix is not used on real data (the weak ladder reaches 1e-22 to 1e-25).
- State gate fmax 1e-15 on |F| (the D 55.0351 M 48 state has 1.6e-19).

## Software

- main 5f2cc71eb34f75f7349195781cff8b0eb72ac68c, worktree `~/Source/choptuik-large-d-542` on branch wip/i542 at
  efe0b1a5 (main plus the pin bump of `hp/modecount_cx`: multidouble =6.4.0, multishoot =5.1.0). hp built natively
  (`hp/build.sh`, low-memory recipe, 911 s).
- `modecount_check.py` on the D 30.0688 M 48 kf 13 state: all checks pass.
- python 3.14.10, numpy 2.5.4, mpmath 1.3.0, python-flint 0.9.0.

## Files

- `step0/`: build logs and `modecount_check` logs.
- `pilot_D55.log`, `pilot_D55/`: the stopped pilot (rows, the phys control's vector `vec_*_control_phys.npz`), `selftest.log`
  (34 s, all checks pass), `pilot_driver.log`.
- `launches/`: five earlier launches that failed before the stage-A fix, kept for the record.
- `diag/`: ladder, fit and diagnosis logs and scripts.
- `code/`: the scripts that ran, with `SHA256SUMS`.
- `beyn/`: the Beyn pre-check (t5d, 2026-12-02, written after the run).
  - `beyn_planted.py`: one planted zero, S_pl(tau) = S0 (I - x x^H) + tau y x^H, so the only determinant zero is tau = 0 with
    null vector x. The contour sum is the trapezoid on N = 8 nodes, circle of radius 1, solves in double-double
    (`multidouble.dd_solve`). S0 is the real D 55.0351 M 48 matrix at lambda = 1.7 (`real`), a synthetic matrix without junk
    (`clean`) or one with a junk ladder (`ladder`). `BMUT=1` changes the quadrature weight and must fail (`clean_mut`).
  - `final/`: the four runs with that script, noise added = 0, so the numbers are pure double-double rounding:

    | kind | sigma_min(S0), upper bound | max abs S^-1 b | abs x_est, circle around the zero | 1 - abs cos | abs x_est, circle without a zero |
    |---|---|---|---|---|---|
    | clean | 0.943 | 1.25 | 0.778 | 0 | 1.2e-4 (trapezoid aliasing, (1/3)^8) |
    | ladder | 2.0e-17 | 4.7e14 | 0.945 | 1.6e-3 | 3.7e-2 |
    | real | 3.7e-22 | 2.5e28 | 1.5e25 | 1.0 | 7.8e24 |
    | clean_mut | 0.943 | 1.25 | 0.978 | 1.0 | 1.0 |

    The real case misses by 25 decades, so its verdict does not depend on a threshold. The mutant fails as it must.
  - `noise_est.py`, `noise_est_M48.log`, `noise_est2.py`, `noise_est2.log`, `noise_est2.json`: the second difference of the
    double-double mode matrix at lambda = -h, 0, h (h = 2^-56, 2^-55, 2^-54). It does not grow like h^2 (curvature would
    give 4x and 16x; measured 1.6x and 1.3x), so it is build noise, not curvature. Scaled Frobenius 2.3e-20 per matrix
    (4.1e-22 relative).
  - `noise_struct.py`, `noise_struct_M48.log`: where the noise sits. 73% of noise^2 is in the 10 largest entries, in rows
    of blocks 20-21 and columns of blocks 22-23 (some in blocks 0-1). The largest entry has relative noise 1.4e-19.
  - `law_check.py`, `law_check.txt`: the noise law floor ~ 1e-32 (max |S^-1 b|)^2 against the planted runs, and the precision it requires.
  - `prefinal/`: the first planted runs, from the script before `BMUT` and `sigma_min` were added. Stopped part-way.
  - `graph/`: `plot_beyn_noise.py` and `beyn_noise.svg` (floor of the contour sum against the largest |S^-1 b|).
