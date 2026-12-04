#!/bin/bash
# box9: the h = 1e-9 box about refine_a by step5_run.py (box, export), then the five runs on it and the start cover
S=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad
R=$HOME/Source/choptuik-large-d-raw/I1158-dh370/box9
PY=$HOME/Source/venv-i800/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
t0=$(date +%s)
cd $HOME/Source/choptuik-1158box9/solver/proof || exit 9
$PY step5_run.py 2 --commit=7014f7ec --work=$S/box9work --raw=$R --py=$PY --jobs=1 --only=c1box_1e-9,c1exp_M3_1e-9
echo "step5_run exit $?"
W=$S/box9work/solver/proof
cd $W || exit 9
B=data/A_M_box_M3_1e-9.json
SUB=1.077526366430583e-11,1e-16
mkdir -p $R/logs
run() { # name, command...
  n=$1; shift
  s=$(date +%s)
  nice -n 10 "$@" > logs/$n.log 2>&1
  c=$?
  cp -p logs/$n.log $R/logs/$n.log
  echo "$n exit $c seconds=$(( $(date +%s)-s ))"
}
run A_M_krawczyk_M3_1e-9 $PY certify_M.py krawczyk --box=$B --best --shrink
run A_M_controls_M3_1e-9 $PY certify_M.py controls --box=$B --sub=$SUB
run A_M_hier_M3_1e-9 $PY certify_M.py krawczyk --box=$B --sub=$SUB --hier
run A_M_hier_M3_1e-9_mutate $PY certify_M.py krawczyk --box=$B --sub=$SUB --hier --mutate=hier
run A_M_recheck_M3_1e-9 $PY certify_M_recheck.py $B --sub=$SUB
run start_cover_M3_1e-9 $PY start_cover_M2.py --box=$B --rerun
echo "seconds=$(( $(date +%s)-t0 ))" > $S/box9/done
