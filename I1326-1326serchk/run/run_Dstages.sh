#!/bin/sh
# run_Dstages.sh n ...: reach D = 1000 from D = infinity through D = 4000 and 2000, on M 17
O=/Users/nathan/Source/out-1326serchk
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Source/choptuik-1326serchk/solver/inner_conv || exit 1
run() { nice -n 12 /Users/nathan/Source/venv-1274/bin/python series_state_check.py newton --var=v --M 17 --bits 900 "$@"; }
for n; do
    case $n in 9) J=97;; 10) J=104;; 11) J=110;; esac
    from=$O/lad/n${n}_M33.txt
    for D in 4000 2000 1000; do
        to=$O/nk/n${n}_D$D.json
        run --D $D --J $J --state=$from --steps=3 --out=$to > $O/nk/n${n}_D$D.log 2>&1
        echo "$n D $D $(date -u +%H:%M) $(tail -1 $O/nk/n${n}_D$D.log | cut -c1-200)"
        from=$to
    done
    run --D 1000 --J $J --state=$from --steps=4 --out=$from > $O/nk/n${n}_D1000_b.log 2>&1
    echo "$n exit $? $(date -u +%H:%M) $(tail -1 $O/nk/n${n}_D1000_b.log | cut -c1-200)"
done
