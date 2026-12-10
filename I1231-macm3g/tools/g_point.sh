#!/bin/bash
# g_point.sh NAME M START_FILE JAC KC NODES PRED THREADS : one lift with --nodes (renode at the start's M), ks 600, tag lift1231g
NAME=$1; M=$2; START=$3; JAC=$4; KC=$5; NODES=$6; PRED=$7; TH=$8
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3f
PY=$HOME/Source/venv-macm3-i1153/bin/python; HP=$HOME/Source/choptuik-i1153m3/hp
cd $O
$PY tools/run_point.py ${NAME} $PRED $HP $PY -- --M=$M --start=$O/inputs/$START --threads=$TH --tag=lift1231g \
  --out=$O/out/lift_${NAME}.jsonl --no_dtau_timing --kc=$KC --ks=600 --nodes=$NODES --renode_h=0.001 --jac=$JAC
echo "$NAME exit $?" >> $O/logs/points.exit
cp -p $HP/data/lowD_states/lift1231g*_M${M}*.npz $O/states/ 2>/dev/null
