#!/bin/sh
# run_nk.sh Mfrom Mto n ...: one step of the second program from each state lad/nN_M<from>.txt on the cut M<to>
O=/Users/nathan/Source/out-1326serchk
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Source/choptuik-1326serchk/solver/inner_conv || exit 1
from=$1 to=$2; shift 2
for n; do
    nice -n 12 /Users/nathan/Source/venv-1274/bin/python series_state_check.py newton --var=v --state=$O/lad/n${n}_M$from.txt --M $to --bits 900 --steps=1 --out=$O/nk/n${n}_M${from}_to$to.json > $O/nk/n${n}_M${from}_to$to.log 2>&1
    echo "$n exit $? $(tail -1 $O/nk/n${n}_M${from}_to$to.log)"
done
