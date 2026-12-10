#!/bin/bash
# m192_node.sh D KS PRED_WALL_S THREADS : one M 160 -> 192 lift with a node at 0.9 added to the start's 13 nodes, f64 Jacobian, tag lift1231n9
D=$1; KS=$2; PRED=$3; TH=$4
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3d
PY=$HOME/Source/venv-macm3-i1153/bin/python; HP=$HOME/Source/choptuik-i1153m3/hp
Df=$($PY -c "print(f'{float(\"$D\"):.4f}')")
cd $O
$PY tools/run_point.py D${D}_n9_ks$KS $PRED $HP $PY -- --M=192 --start=$O/inputs/lift1231_D${Df}_M160.npz --threads=$TH --tag=lift1231n9 \
  --out=$O/out/lift_D${D}_n9_ks$KS.jsonl --no_dtau_timing --ks=$KS --jac=f64 --renode_h=0.001 \
  --nodes=0.005,0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.8,0.9
echo "D $D M192 n9 ks $KS exit $?" >> $O/logs/points.exit
cp -p $HP/data/lowD_states/lift1231n9*_D${Df}_M192*.npz $O/states/ 2>/dev/null
