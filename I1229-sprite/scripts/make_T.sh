#!/bin/zsh
# Rebuild the copies the proposed text is checked on (trees/T: the patched tree + proposed_text.diff; trees/T2: T + fold_text.diff and the new json).
# Run from ~/out1229 after scripts/build_text.py text and scripts/build_text_fold.py text.
set -e
rm -rf trees/T trees/T2
cp -r tree_base trees/T
cp ~/w1229/hp/track_c.py trees/T/hp/track_c.py
cp ~/w1229/hp/data/delta_series.csv trees/T/hp/data/delta_series.csv
for f in README.md notes/LARGE_D_WALL.md notes/QUADRATIC_FORMULA.md check_numbers.py data/float64_audit.csv; do cp text/b/$f trees/T/$f; done
cp -r trees/T trees/T2
for f in README.md notes/LARGE_D_WALL.md check_numbers.py data/float64_audit.csv; do cp text/c/$f trees/T2/$f; done
cp runs/fold_fix_all.json trees/T2/hp/data/track_c_fold.json
# then: ~/venv/bin/python ~/w1229/hp/checks_partial.py [--selftest] --root=$HOME/out1229/trees/T   (and T2)
