#!/bin/bash
# m128_point.sh D KS PRED_WALL_S THREADS (the stop limit is twice the prediction) : one M 128 resume, exact Jacobian
D=$1; KS=$2; PRED=$3; TH=$4
L=$HOME/Source/choptuik-large-d-raw-i1153; O=$L/I1231-macm3d
PY=$HOME/Source/venv-macm3-i1231b/bin/python; HP=$HOME/Source/choptuik-i1231m3b/hp
Df=$($PY -c "print(f'{float(\"$D\"):.4f}')")
cd $O
$PY tools/run_point.py D$D $PRED $HP $PY -- --M=128 --start=$O/inputs/lift1231_D${Df}_M96.npz --threads=$TH --tag=lift1231 \
  --out=$O/out/lift_D$D.jsonl --no_dtau_timing --kc=80 --ks=$KS --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7 \
  --it_max=25 --jac=dd
echo "D $D exit $?" >> $O/logs/points.exit
cp -p $HP/data/lowD_states/lift1231*_D${Df}_M128*.npz $O/states/ 2>/dev/null
