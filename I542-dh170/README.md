# I542-dh170: null vectors of the D 54-61 extra mode-matrix zeros, with controls and planted truth

Machine: dh170-fedora (i7-7700, 8 threads, Fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/542

Written 2026-12-02 by t5d before any real-zero data. Plan: issue #542, comment 7358244417; approved by t5.

## Pre-declared

- Verdict bars (fixed in the plan, not moved): resolved = m1, m2, r(64) each at most 10x the controls' largest;
  artifact = any of them at least 100x the controls' largest; undetermined in between. Floor 1e-12.
- The `_blk` (block-scaled) and `_phys` (unscaled) variants of m1, m2, k* and the verdicts are secondary. They were
  declared before the data. The verdict of record is the posted one (Ruiz-scaled unknowns).
- Instrument v2 (`inst542dd.py`, with `inst542.py`): the null vector comes from double-double inverse iteration
  (`multidouble.dd_solve`) on the Taylor model of the mode matrix about an f64 centre. The posted float64 smallest-
  singular-triplet Newton is replaced because the Ruiz-scaled matrix has about 9 singular values below 1e-12 at every
  lambda, down to about 3e-17; float64 cannot isolate a zero among them. The synthetic selftest keeps the float64
  Newton as a control that must fail, and a `ddfloat` mutation that must fail the selftest.
- Zero search: complex secant on ln det (hp's `mode_det` at a double-double lambda), best iterate kept.

## Software

- main 5f2cc71eb34f75f7349195781cff8b0eb72ac68c, worktree `~/Source/choptuik-large-d-542`, hp built natively
  (`hp/build.sh`, low-memory recipe, 911 s). `hp/modecount_cx` is built with its pins bumped to multidouble =6.4.0
  and multishoot =5.1.0 (main's =5.4.0 and =4.1.0 do not build: E0308 on `Rate::new`). The bump is not committed.
- `modecount_check.py` on the D 30.0688 M 48 kf 13 state: all checks pass; its `--mutate=dmat` control exits 1.
- python 3.14, numpy 2.5.4, mpmath 1.3.0 (planted zeros), python-flint 0.9.0.
