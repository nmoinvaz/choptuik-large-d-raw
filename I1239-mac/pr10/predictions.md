# PR 10 (modecount_circle.circle on circle::circle): predictions, written before the run

- `circle_check.py` (the 10 planted cases and 6 alias cases of modecount_circle_planted.py, n0 20): exit 0. The
  sample angles are the same bits (2 pi t; double-double sin and cos rounded once against macOS's libm, both correctly
  rounded almost everywhere), so the evaluations are shared nearly all (expected all), the windings equal to 1e-12,
  the same points, and the zeros apart by far less than their estimates (expected 1e-12 or less).
- `--mutate=arg`: exit 1, every nonzero winding turned over.
- Cost: seconds (the planted det is a formula).
