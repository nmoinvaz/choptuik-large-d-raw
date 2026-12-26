#!/bin/bash
P=/home/nathan/Source/venv-1326s5/bin/python; S=/home/nathan/Source/choptuik-89hb/solver/inner_conv/far_weighted_whole.py
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for m in "" drop colnorm noweight noharm; do
  n=${m:-base}
  if [ -z "$m" ]; then nice -n 12 $P $S check > final_check_$n.log 2>&1; else nice -n 12 $P $S check --mutate=$m > final_check_$n.log 2>&1; fi
  echo "$n exit $?" >> final_checks.exit
done
