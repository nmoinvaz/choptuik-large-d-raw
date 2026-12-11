#!/bin/bash
# n_point.sh NAME M START_FILE TAG PRED_S [extra lift args] : a full two-pass lift
NAME=$1; M=$2; START=$3; TAG=$4; PRED=$5; shift 5
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3h
PY=$HOME/Source/venv-macm3-i1236/bin/python; HP=$HOME/Source/choptuik-i1236m3/hp
cd $O; mkdir -p out logs states
$PY tools/run_point.py $NAME $PRED $HP $PY -- --M=$M --start=$START --threads=8 --tag=$TAG \
  --out=$O/out/lift_${NAME%_resume}.jsonl --no_dtau_timing --accept=1e-25 --floor_ratio=0.1 --jac=f64 "$@"
echo "$NAME exit $?" >> $O/logs/points.exit
cp -p $HP/data/lowD_states/${TAG}*_M${M}*.npz $O/states/ 2>/dev/null
