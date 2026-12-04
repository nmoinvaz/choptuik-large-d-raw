#!/bin/bash
# run_set.sh TREE PY OUTDIR: the scripts that call final_fit.weighted_series, and the quoted checks, with their stdout kept
T=$1; PY=$2; O=$3; mkdir -p $O
cd $T/solver/data
for spec in "final_fit|../final_fit.py" "final_fit_range|../final_fit.py --range" "final_fit_plant|../final_fit.py --plant" "final_fit_plant_mutate|../final_fit.py --plant --mutate" "formula|../formula.py" "highd_check|../highd_check.py" "candidates|../candidates.py" "rational_fit|../rational_fit.py"; do
  n=${spec%%|*}; c=${spec#*|}
  timeout 900 nice -n 10 $PY -X utf8 $c > $O/$n.out 2> $O/$n.err; echo $? > $O/$n.exit
done
cd $T && timeout 900 $PY -X utf8 check_numbers.py > $O/check_numbers.out 2> $O/check_numbers.err; echo $? > $O/check_numbers.exit
echo done > $O/set.done
