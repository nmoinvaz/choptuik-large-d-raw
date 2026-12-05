#!/bin/bash
# #1206 final reports (final_report.py) at n_s -18.2 for the three coefficient files; run after run_final.sh
RAW=$HOME/Source/choptuik-large-d-raw/I1206-dh170
PY=$HOME/Source/choptuik-1169-bump-venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
cd "$RAW/scripts" || exit 1
nice -n 10 $PY -I final_report.py --ns -18.2 --K 40 --drop-below 650 --tag drop650_K40 > "$RAW/final/final_drop650_K40.out" 2>&1
nice -n 10 $PY -I final_report.py --ns -18.2 --K 32 --tag primary_K32 > "$RAW/final/final_primary_K32.out" 2>&1
nice -n 10 $PY -I final_report.py --ns -18.2 --K 48 --tag primary_K48 > "$RAW/final/final_primary_K48.out" 2>&1
for f in K40_drop650 K32 K48; do
  nice -n 10 $PY -I gap_by_D.py "$HOME/Source/choptuik-1206/hp/data/formula_cut_refit_ns-18.2_$f.json" > "$RAW/final/gap_by_D_$f.out" 2>&1
done
echo reports done
