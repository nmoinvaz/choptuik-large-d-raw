#!/bin/bash
# #1206 Amendment 6: coefficient files, final reports and checks at n_s -18.2 with D read exactly. K 40 is the selected K; K 32 and K 48 as in the first run.
# The first run's files (hp/data/formula_cut_refit_ns-18.2_*.json) stay; the new ones carry _exactD. Amendment 5 (drop650) is not run.
RAW=$HOME/Source/choptuik-large-d-raw/I1206-dh170
X=$RAW/exactD
PY=$HOME/Source/choptuik-1169-bump-venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_DIR=$HOME/Source/choptuik-1206x/hp GAP_OUT=$X/final
mkdir -p $X/coef $X/final
T=$RAW/step1/tilted_points.csv
D=$HOME/Source/choptuik-1206x/hp/data
cd "$HOME/Source/choptuik-1206x/hp" || exit 1
for K in 32 40 48; do
  ( nice -n 10 $PY -I formula_cut_refit.py --tilted $T --ns -18.2 --K $K --out $D/formula_cut_refit_ns-18.2_K${K}_exactD.json > $X/coef/K$K.out 2>&1 ) &
done
cd "$RAW/scripts" || exit 1
for K in 32 40 48; do
  ( nice -n 10 $PY -I final_report.py --ns -18.2 --K $K --tag primary_K$K --out $X/final > $X/final/final_primary_K$K.out 2>&1 ) &
done
wait
for K in 32 40 48; do
  nice -n 10 $PY -I eval_check.py $D/formula_cut_refit_ns-18.2_K${K}_exactD.json > $X/final/eval_check_K$K.out 2>&1
  echo "eval_check K $K exit $?" >> $X/final/eval_check_exit.txt
  nice -n 10 $PY -I gap_by_D.py $D/formula_cut_refit_ns-18.2_K${K}_exactD.json > $X/final/gap_by_D_K$K.out 2>&1
done
nice -n 10 $PY -I ladder_row_shift.py $D/formula_cut_refit_ns-18.2_K40_exactD.json > $X/final/ladder_row_shift_K40.out 2>&1
echo exactD2 done
