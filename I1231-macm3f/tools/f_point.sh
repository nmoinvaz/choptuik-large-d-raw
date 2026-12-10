#!/bin/bash
# f_point.sh NAME M START_FILE JAC KC PRED THREADS : one lift with the start's own nodes, ks 600, tag lift1231f (nothing resumes)
NAME=$1; M=$2; START=$3; JAC=$4; KC=$5; PRED=$6; TH=$7
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3f
PY=$HOME/Source/venv-macm3-i1153/bin/python; HP=$HOME/Source/choptuik-i1153m3/hp
cd $O
$PY tools/run_point.py ${NAME} $PRED $HP $PY -- --M=$M --start=$O/inputs/$START --threads=$TH --tag=lift1231f \
  --out=$O/out/lift_${NAME}.jsonl --no_dtau_timing --kc=$KC --ks=600 --jac=$JAC
echo "$NAME exit $?" >> $O/logs/points.exit
cp -p $HP/data/lowD_states/lift1231f*_M${M}*.npz $O/states/ 2>/dev/null
