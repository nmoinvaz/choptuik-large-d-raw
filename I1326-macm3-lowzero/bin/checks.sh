#!/bin/bash
# the counts, their controls and the CSV's script with its mutations; prints each exit code
O=$HOME/Source/out-1326x3 WT=$HOME/Source/choptuik-1326x3 PY=$HOME/Source/venv-360n/bin/python
run() { echo "\$ $*"; "$@" > "$O/seed/last.out" 2>&1; rc=$?; grep -E 'FAIL|ZERO cell|points,|boundary:|^control|rows$' "$O/seed/last.out" | cut -c1-200; echo "rc $rc"; }
cd "$O" || exit 2
run bin/x2cells.sh
run bin/x2cells.sh --plant=3.56,0.20 --expect=3
run bin/x2cells.sh --plant=3.56,0.20 --expect=3 --mutate=noplant
cd "$WT/solver/inner_stokes" || exit 2
N=(third_zero.py cells --grid=$O/new5/seed_grid.jsonl --grid=$O/new5/grid.jsonl --A=6.862253155,0.075,5 --w=0.452467316,0.025,5 --max_move=0.03 --plant=6.98,0.465 --expect=1)
run "$PY" "${N[@]}"
run "$PY" "${N[@]}" --mutate=noplant
cd "$O" || exit 2
run "$PY" -I boxcount.py --expect=0
run "$PY" -I boxcount.py --plant=7.2,0.47 --expect=1
run "$PY" -I boxcount.py --plant=7.2,0.47 --expect=1 --mutate=noplant
run "$PY" -I boxcount.py --expect=0 --mutate=top
cd "$WT" || exit 2
C=("$PY" solver/inner_stokes/low_zeros_by_M.py "$O")
run "${C[@]}" solver/inner_stokes/data/low_zeros_by_M.csv
for m in step radius control; do run "${C[@]}" "$O/seed/mut.csv" --mutate=$m; done
git status --short
