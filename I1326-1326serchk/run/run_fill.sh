#!/bin/sh
# solution 2 on M 25, then one step of 6 and 7 from M 41 to M 49
O=/Users/nathan/Source/out-1326serchk
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Source/choptuik-1326serchk/solver/inner_conv || exit 1
nice -n 12 /Users/nathan/Source/venv-1274/bin/python series_state_check.py newton --var=v --state=$O/lad/n2_M17.txt --M 25 --bits 900 --steps=2 --out=$O/nk/n2_M25.json > $O/nk/n2_M25.log 2>&1
echo "n2 exit $? $(date -u +%H:%M)"
$O/run_nk49.sh 6 7
