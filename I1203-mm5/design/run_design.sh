#!/bin/bash
# The main design run of criteria.md, then its controls on the sets they name. From this folder. Exit codes go to run_rc.txt.
# -B, not PYTHONDONTWRITEBYTECODE: -I ignores PYTHON* variables
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PY=$HOME/venv-i1157/bin/python
date -u '+%Y-%m-%d %H:%M:%S UTC start' > launch.txt
$PY -B -I design_fit.py noise > noise.txt; echo "noise $?" >> run_rc.txt
$PY -B -I design_fit.py selftest > selftest.txt; echo "selftest $?" >> run_rc.txt
$PY -B -I design_fit.py selftest --mutate=lowenv > selftest_mutate_lowenv.txt; echo "selftest_lowenv $?" >> run_rc.txt
nice -n 10 $PY -B -I design_fit.py run ../fits/table_gamma.csv design.json --procs=15 --step4=../fits/planted.json > design.txt 2> design.err
echo "run $?" >> run_rc.txt
date -u '+%Y-%m-%d %H:%M:%S UTC main run done' >> launch.txt
