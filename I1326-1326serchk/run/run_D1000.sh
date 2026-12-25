#!/bin/sh
# run_D1000.sh n ...: solve at D = 1000 on M 17 from the D = infinity state M 33, 3 steps and then 4 more
O=/Users/nathan/Source/out-1326serchk
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Source/choptuik-1326serchk/solver/inner_conv || exit 1
run() { nice -n 12 /Users/nathan/Source/venv-1274/bin/python series_state_check.py newton --var=v --D 1000 --M 17 --bits 900 "$@"; }
for n; do
    case $n in 6) J=90;; 7) J=98;; 8) J=91;; 9) J=97;; 10) J=104;; 11) J=110;; esac
    run --state=$O/lad/n${n}_M33.txt --J $J --steps=3 --out=$O/nk/n${n}_D1000.json > $O/nk/n${n}_D1000.log 2>&1
    run --state=$O/nk/n${n}_D1000.json --J $J --steps=4 --out=$O/nk/n${n}_D1000.json > $O/nk/n${n}_D1000_b.log 2>&1
    echo "$n exit $? $(date -u +%H:%M) $(tail -1 $O/nk/n${n}_D1000_b.log | cut -c1-200)"
done
