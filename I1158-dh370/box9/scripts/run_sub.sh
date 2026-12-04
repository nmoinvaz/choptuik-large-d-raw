#!/bin/bash
# box9: controls, hier, hier mutation and recheck on the h = 1e-9 box about refine_a, at that box's own largest passing half-width
S=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad
R=$HOME/Source/choptuik-large-d-raw/I1158-dh370/box9
PY=$HOME/Source/venv-i800/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
cd $S/box9work/solver/proof || exit 9
B=data/A_M_box_M3_1e-9.json
SUB=9.697737297875248e-12,1e-16
mkdir -p $R/logs_sub
run() { n=$1; shift; s=$(date +%s); nice -n 10 "$@" > logs/$n.log 2>&1; c=$?; cp -p logs/$n.log $R/logs_sub/$n.log; echo "$n exit $c seconds=$(( $(date +%s)-s ))"; }
run A_M_controls_M3_1e-9 $PY certify_M.py controls --box=$B --sub=$SUB
run A_M_hier_M3_1e-9 $PY certify_M.py krawczyk --box=$B --sub=$SUB --hier
run A_M_hier_M3_1e-9_mutate $PY certify_M.py krawczyk --box=$B --sub=$SUB --hier --mutate=hier
run A_M_recheck_M3_1e-9 $PY certify_M_recheck.py $B --sub=$SUB
