#!/bin/bash
# #1206 Amendment 6: the registered runs with D read exactly, and the float-reader controls. Six jobs at a time, each one process, under nice.
# usage: run_exactD.sh   (from anywhere; writes into ../exactD)
cd "$(dirname "$0")" || exit 1
export HP_DIR=$HOME/Source/choptuik-1206x/hp PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/choptuik-1169-bump-venv/bin/python
X=../exactD
mkdir -p $X/real $X/real_float $X/plants $X/plants_float $X/diag
job() { name=$1; shift; echo "$(date -u +%H:%M:%S) start $name"; /usr/bin/time -f "$name %e s %M KB" "$@" > "$X/$name.out" 2> "$X/$name.err"; echo "$(date -u +%H:%M:%S) end $name exit $?"; }
export -f job; export PY X
run() { echo "$1|${*:2}"; }
{
 run real_primary          env D_READER=exact $PY -I scan_real.py --tag primary --out $X/real
 run real_primary_float    env D_READER=float $PY -I scan_real.py --tag primary --out $X/real_float
 run plants                env D_READER=exact $PY -I plants.py --out $X/plants
 run plants_float          env D_READER=float $PY -I plants.py --out $X/plants_float
 run real_floor1e-23       env D_READER=exact $PY -I scan_real.py --tag floor1e-23 --floor 1e-23 --out $X/real
 run real_floor1e-21       env D_READER=exact $PY -I scan_real.py --tag floor1e-21 --floor 1e-21 --out $X/real
 run real_tscale_third     env D_READER=exact $PY -I scan_real.py --tag tscale_third --tilted-scale 0.333333 --out $X/real
 run real_tscale_x3        env D_READER=exact $PY -I scan_real.py --tag tscale_x3 --tilted-scale 3 --out $X/real
 run real_incl_excluded    env D_READER=exact $PY -I scan_real.py --tag incl_excluded --include-excluded 1 --out $X/real
 run diag_real_loo         env D_READER=exact $PY -I diag_real_loo.py
 run diag_heldout_S1       env D_READER=exact $PY -I diag_heldout.py
} | xargs -P 6 -I{} bash -c 'IFS="|" read -r n c <<< "{}"; job "$n" nice -n 10 $c'
echo all done
