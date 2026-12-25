#!/bin/sh
# D = infinity fields on the M 33 states, then the control on solution 6
O=/Users/nathan/Source/out-1326serchk
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Source/choptuik-1326serchk/solver/inner_conv || exit 1
PY=/Users/nathan/Source/venv-1274/bin/python
nice -n 12 $PY series_state_check.py table --what=fields --csv=data/series_state_fields.csv --states $O/lad/n6_M33.txt $O/lad/n7_M33.txt $O/lad/n8_M33.txt $O/lad/n9_M33.txt $O/lad/n10_M33.txt $O/lad/n11_M33.txt
echo "table exit $?"
nice -n 12 $PY series_state_check.py fields --state=$O/lad/n6_M33.txt --mutate=product --tol 1e-2 > $O/logs/fields_control_n6.log 2>&1
echo "control exit $?"
