#!/bin/bash
# chain_m192.sh: D 3.72 ... 3.8 at M 192 in turn (f64 Jacobian, ks 400, 4 threads), each under run_point.py's stop rules
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3d
PY=$HOME/Source/venv-macm3-i1153/bin/python; HP=$HOME/Source/choptuik-i1153m3/hp
for D in 3.72 3.74 3.75 3.76 3.78 3.8; do
  Df=$($PY -c "print(f'{float(\"$D\"):.4f}')")
  cd $O
  $PY tools/run_point.py D$D 1300 $HP $PY -- --M=192 --start=$O/inputs/lift1231_D${Df}_M160.npz --threads=4 --tag=lift1231 \
    --out=$O/out/lift_D$D.jsonl --no_dtau_timing --ks=400
  echo "D $D M192 exit $?" >> $O/logs/points.exit
  cp -p $HP/data/lowD_states/lift1231*_D${Df}_M192*.npz $O/states/ 2>/dev/null
done
