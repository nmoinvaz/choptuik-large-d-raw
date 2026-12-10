#!/bin/bash
# pass 2 from the new-node M 512 state, tag lift1231h
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3g
PY=$HOME/Source/venv-macm3-i1236/bin/python; HP=$HOME/Source/choptuik-i1236m3/hp
cd $O; mkdir -p out logs states
$PY tools/run_point.py D3.06875_pass2call2 6000 $HP $PY -- --M=512 --start=$O/inputs/lift1231_nodehalf_D3.068750_M512_start.npz --threads=8 --tag=lift1231h \
  --out=$O/out/lift_D3.06875.jsonl --no_dtau_timing --no_replan=1 --it_max=1 --accept=1e-25 --floor_ratio=0.1 --jac=f64
echo "pass2 exit $?" >> $O/logs/points.exit
cp -p $HP/data/lowD_states/lift1231h*_M512*.npz $O/states/ 2>/dev/null
