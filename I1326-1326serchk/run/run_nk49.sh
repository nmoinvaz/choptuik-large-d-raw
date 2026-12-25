#!/bin/sh
# run_nk49.sh n ...: one step of the second program on M 49 from its own M 41 state
O=/Users/nathan/Source/out-1326serchk
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Source/choptuik-1326serchk/solver/inner_conv || exit 1
for n; do
    nice -n 12 /Users/nathan/Source/venv-1274/bin/python series_state_check.py newton --var=v --state=$O/nk/n${n}_M33_to41.json --M 49 --bits 900 --steps=1 --out=$O/nk/n${n}_M41_to49.json > $O/nk/n${n}_M41_to49.log 2>&1
    echo "$n exit $? $(date -u +%H:%M) $(tail -1 $O/nk/n${n}_M41_to49.log | cut -c1-260)"
done
