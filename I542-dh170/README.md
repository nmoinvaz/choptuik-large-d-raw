# I542-dh170: null vectors of the D 54-61 extra mode-matrix zeros: instrument, controls, pilot stopped at P1

Machine: dh170-fedora (i7-7700, 8 threads, Fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/542

Written by t5d on 2026-12-02. Plan: issue #542, comment 7358244417, approved by t5; amendment posted after this commit.

## State

- Step 0 (build, `modecount_check`) is done: `step0/`, 54 min 44 s. Its `--mutate=dmat` control exits 1 as it must.
- Pilot of the null-vector test, D 55.0351, M 48, kf 23, stopped at the phys control (P1 failed, exit 2):
  `pilot_D55.log`, `pilot_D55/mode_zeros.csv`. Steps 3 and 4 of the plan were not started.
- `diag/` holds the diagnosis of that stop (`diag_gap_phys.log`, `diag_junk.log`, `diag_proj.log` and their scripts).
  Its reading is a hypothesis, not shown: the weak-ladder junk of the matrix sits below the matrix's own accuracy.
- By t5's order (2026-12-02) the inverse-iteration route is recorded as failed at P1. The next test is Beyn's residue
  vector on the three controls; its files will be added to this folder under `beyn/`.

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
