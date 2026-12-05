#!/bin/bash
# P4 (PLAN.md 13): six plants of rv2_planted at --window=67.767091, one process each, then the verdict. Run from anywhere.
HP=$HOME/Source/choptuik-1198/hp
OUT=$HOME/Source/choptuik-large-d-raw/I1198-dh170/p4/real
PY=$HOME/Source/choptuik-1169-bump-venv/bin/python
SPEC="nodes:60.306291=1.187859e-15,62.009781=1.157161e-15,65.011736=1.113135e-15,67.74217=1.061878e-15"
mkdir -p "$OUT"
cd "$HP" || exit 1
for n in N1 N2 N3 N4 C1 N5; do
    nice -n 10 "$PY" review/rv2_planted.py --window=67.767091 --plant_e="$SPEC" --only=$n --out="$OUT" > "$OUT/$n.log" 2>&1 &
done
wait
"$PY" review/rv2_planted.py --window=67.767091 --verdict="$OUT" > "$OUT/verdict.log" 2>&1
echo "exit $?" >> "$OUT/verdict.log"
touch "$OUT/DONE"
