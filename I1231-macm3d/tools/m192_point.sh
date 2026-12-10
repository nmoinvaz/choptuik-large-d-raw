#!/bin/bash
# m192_point.sh D KS PRED_WALL_S THREADS [JAC] : one M 192 resume, Jacobian JAC (default f64) (the stop limit is twice the prediction)
D=$1; KS=$2; PRED=$3; TH=$4; JAC=${5:-f64}
TAG=ks$KS; [ "$JAC" != f64 ] && TAG=ks${KS}_$JAC
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3d
PY=$HOME/Source/venv-macm3-i1153/bin/python; HP=$HOME/Source/choptuik-i1153m3/hp
Df=$($PY -c "print(f'{float(\"$D\"):.4f}')")
cd $O
$PY tools/run_point.py D${D}_$TAG $PRED $HP $PY -- --M=192 --start=$O/inputs/lift1231_D${Df}_M160.npz --threads=$TH --tag=lift1231 \
  --out=$O/out/lift_D${D}_$TAG.jsonl --no_dtau_timing --ks=$KS --jac=$JAC
echo "D $D M192 $TAG exit $?" >> $O/logs/points.exit
cp -p $HP/data/lowD_states/lift1231*_D${Df}_M192*.npz $O/states/ 2>/dev/null
