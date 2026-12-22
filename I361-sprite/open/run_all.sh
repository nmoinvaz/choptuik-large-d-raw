#!/bin/bash
cd ~/w361g/solver/proof
D=~/out361g/tables_K13_J800_d75.json
OUT=~/out361g
: > $OUT/exit_codes.txt
run() { name=$1; shift; nice -n 10 ~/venv/bin/python route3_open.py "$@" > $OUT/$name.log 2>&1; echo "route3_open.py $* : exit $?  ($(tail -1 $OUT/$name.log))" >> $OUT/exit_codes.txt; }
run identity --identity $D
for m in drop_N4 drop_M2 dup_N3 rest_i1 drop_Ldem; do run identity_mut_$m --identity $D --mutate=$m; done
run lemmas --lemmas $D
run bound --bound $D
for m in eps_small d_small var_small plant; do run bound_mut_$m --bound $D --mutate=$m; done
run head --head $D
run head_mut_hsmall --head $D --mutate=hsmall
run truth --truth $D
run verdict --verdict $D
run planted --planted
run planted_mut_nonu --planted --mutate=nonu
D17=~/out361g/tables_K17_J300_d75.json
run k17_head --head $D17
run k17_bound --bound $D17
run k17_verdict --verdict $D17
date -u >> $OUT/exit_codes.txt
