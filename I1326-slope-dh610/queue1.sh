#!/bin/bash
# second-zero evaluations, one process at a time
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=$HOME/Source/out-1326s
cd $HOME/Source/choptuik-1326s/solver/inner_pert
PY=$HOME/Source/venv-1274/bin/python
P5=$($PY -c "
import json;z=json.load(open('$O/zeros/m5.zero.json'))['zero'];print(','.join(x[:70] for x in z))")
P3=3.770594553,1.128592497,0.280366544,0.010353517
run() { name=$1; shift; echo "$(date -u +%H:%M) start $name"; nice -n 19 $PY first_order_mp.py point "$@" --out=$O/runs/$name.json --log=$O/runs/$name.log > $O/runs/$name.stdout 2>&1; echo "$(date -u +%H:%M) end $name rc $?"; }
run second_M3_rho012 --M=3 --p=$P3 --rho=0.12
ctl() { name=$1; shift; echo "$(date -u +%H:%M) start $name"; nice -n 19 $PY first_order_mp.py check --M=3 --rho=0.12 "$@" --out=$O/runs/$name.json > $O/runs/$name.stdout 2>&1; echo "$(date -u +%H:%M) end $name rc $?"; }
for m in drop q1y q1c start coupling; do ctl ctl_M3_$m --mutate=$m; done
run second_M5_rho012 --M=5 --p=$P5 --rho=0.12
run second_M5_rho020 --M=5 --p=$P5 --rho=0.2
run second_M5_rho012_p384 --M=5 --p=$P5 --rho=0.12 --prec=384 --inttol=1e-40 --N=36
