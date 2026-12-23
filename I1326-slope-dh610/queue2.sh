#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=$HOME/Source/out-1326s
PY=$HOME/Source/venv-1274/bin/python
P3=3.770594553,1.128592497,0.280366544,0.010353517
echo "$(date -u +%H:%M) start refine_M3"
(cd $HOME/Source/choptuik-1326s/solver/proof && nice -n 19 $PY m7_zero_mp.py run --M=3 --rho=0.12 --p=$P3 --max_iters=4 --modes=full --out=$O/zeros/m3.zero.json --log=$O/zeros/m3.zero.log) > $O/zeros/m3.stdout 2>&1
echo "$(date -u +%H:%M) end refine_M3 rc $?"
cd $HOME/Source/choptuik-1326s/solver/inner_pert
pstr() { $PY -c "
import json;z=json.load(open('$O/zeros/$1.zero.json'))['zero'];print(','.join(x[:70] for x in z))"; }
P3R=$(pstr m3); P5=$(pstr m5)
run() { name=$1; shift; echo "$(date -u +%H:%M) start $name"; nice -n 19 $PY first_order_mp.py point "$@" --out=$O/runs/$name.json --log=$O/runs/$name.log > $O/runs/$name.stdout 2>&1; echo "$(date -u +%H:%M) end $name rc $?"; }
ctl() { name=$1; shift; echo "$(date -u +%H:%M) start $name"; nice -n 19 $PY first_order_mp.py check --M=3 --rho=0.12 "$@" --out=$O/runs/$name.json > $O/runs/$name.stdout 2>&1; echo "$(date -u +%H:%M) end $name rc $?"; }
run second_M3r_rho012 --M=3 --p=$P3R --rho=0.12
run second_M3r_rho020 --M=3 --p=$P3R --rho=0.2
run second_M5_rho012 --M=5 --p=$P5 --rho=0.12
for m in drop coupling; do ctl ctl_M3_$m --mutate=$m; done
run second_M5_rho020 --M=5 --p=$P5 --rho=0.2
run second_M5_rho012_p384 --M=5 --p=$P5 --rho=0.12 --prec=384 --inttol=1e-40 --N=36
for m in q1y q1c start; do ctl ctl_M3_$m --mutate=$m; done
