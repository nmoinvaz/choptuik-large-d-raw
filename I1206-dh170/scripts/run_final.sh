#!/bin/bash
# #1206 coefficient files (hp/data of the worktree) and the final reports; one process at a time under nice
RAW=$HOME/Source/choptuik-large-d-raw/I1206-dh170
PY=$HOME/Source/choptuik-1169-bump-venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
mkdir -p "$RAW/coef" "$RAW/final"
cd "$HOME/Source/choptuik-1206/hp" || exit 1
T=../../choptuik-large-d-raw/I1206-dh170/step1/tilted_points.csv
nice -n 10 $PY -I formula_cut_refit.py --tilted $T --ns -18.2 --K 40 --drop-below 650 --out data/formula_cut_refit_ns-18.2_K40_drop650.json > "$RAW/coef/K40_drop650.out" 2>&1
nice -n 10 $PY -I formula_cut_refit.py --tilted $T --ns -18.2 --K 32 --out data/formula_cut_refit_ns-18.2_K32.json > "$RAW/coef/K32.out" 2>&1
nice -n 10 $PY -I formula_cut_refit.py --tilted $T --ns -18.2 --K 48 --out data/formula_cut_refit_ns-18.2_K48.json > "$RAW/coef/K48.out" 2>&1
echo final done
