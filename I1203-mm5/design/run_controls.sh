#!/bin/bash
# Mutation controls of criteria.md section 6 on the rerun's code. From this folder; exit codes go to controls_rc.txt.
# No set passes, so tau0 and noneg run on A5 (the largest set), and ignorenew on N9 with A5 (the set must equal N9).
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PY=$HOME/venv-i1157/bin/python
T=../fits/table_gamma.csv
date -u '+%Y-%m-%d %H:%M:%S UTC start' > controls_launch.txt
nice -n 10 $PY -B -I design_fit.py run $T mutate_tau0.json --sets=A5 --mutate=tau0 --procs=2 > mutate_tau0.txt 2> mutate_tau0.err; echo "tau0 $?" >> controls_rc.txt
nice -n 10 $PY -B -I design_fit.py run $T mutate_noneg.json --sets=A5 --mutate=noneg --procs=2 > mutate_noneg.txt 2> mutate_noneg.err; echo "noneg $?" >> controls_rc.txt
nice -n 10 $PY -B -I design_fit.py run $T mutate_ignorenew.json --sets=N9,A5 --mutate=ignorenew --procs=2 > mutate_ignorenew.txt 2> mutate_ignorenew.err; echo "ignorenew $?" >> controls_rc.txt
date -u '+%Y-%m-%d %H:%M:%S UTC controls done' >> controls_launch.txt
