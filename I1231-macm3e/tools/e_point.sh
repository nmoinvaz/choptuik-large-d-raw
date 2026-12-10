#!/bin/bash
# e_point.sh NAME M START_FILE JAC NODES KC PRED_WALL_S THREADS : one lift (the stop limit is twice the prediction), ks 600, renode h 0.001, tag lift1231e
NAME=$1; M=$2; START=$3; JAC=$4; NODES=$5; KC=$6; PRED=$7; TH=$8
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3e
if [ "$M" -le 128 ]; then PY=$HOME/Source/venv-macm3-i1231b/bin/python; HP=$HOME/Source/choptuik-i1231m3b/hp
else PY=$HOME/Source/venv-macm3-i1153/bin/python; HP=$HOME/Source/choptuik-i1153m3/hp; fi
cd $O
$PY tools/run_point.py ${NAME} $PRED $HP $PY -- --M=$M --start=$O/inputs/$START --threads=$TH --tag=lift1231e \
  --out=$O/out/lift_${NAME}.jsonl --no_dtau_timing --kc=$KC --ks=600 --nodes=$NODES --renode_h=0.001 --jac=$JAC
echo "$NAME exit $?" >> $O/logs/points.exit
cp -p $HP/data/lowD_states/lift1231e*_M${M}*.npz $O/states/ 2>/dev/null
