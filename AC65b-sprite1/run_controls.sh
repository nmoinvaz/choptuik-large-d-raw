#!/bin/bash
# usage: run_controls.sh OUTFILE ; runs each control, logs "[name] exit E (expected X) : cmd" and the deciding lines
cd CHECKOUT/solver/harmony/magnetism; source VENV/bin/activate
O=SPRITE_OUT; Z=$O/zeros_N130.json
run() { name=$1; exp=$2; shift 2; nice -n 10 python3 -I "$@" > $O/ctl_$name.txt 2>&1; e=$?; echo "[$name] exit $e (expected $exp) : $*"; }
run planted 0 wavemap_hierarchy.py planted --K 9 --N 100 --dps 400
for m in weight coef drop eps b1; do run planted_mutate_$m 1 wavemap_hierarchy.py planted --K 9 --N 100 --dps 400 --mutate=$m; done
run gauge 0 wavemap_hierarchy.py gauge --K 9 --N 100 --dps 400
for m in weight coef drop eps b1; do run gauge_mutate_$m 1 wavemap_hierarchy.py gauge --K 9 --N 100 --dps 400 --mutate=$m; done
for f in delta eps; do
  run residual_$f 0 wavemap_hierarchy.py residual --form $f --zeros $Z --branch 1 --K 9 --N 100 --dps 400
  for m in weight coef drop eps b1; do run residual_${f}_mutate_$m 1 wavemap_hierarchy.py residual --form $f --zeros $Z --branch 1 --K 9 --N 100 --dps 400 --mutate=$m; done
done
run diverge 0 wavemap_hierarchy.py diverge --form eps --zeros $Z --branch 1 --dps 1000
run diverge_mutate_weight 1 wavemap_hierarchy.py diverge --form eps --zeros $Z --branch 1 --dps 1000 --mutate=weight
run order0_mutate_coef 1 wavemap_hierarchy.py order0 --dps 450 --Nlam 130 --mutate=coef
