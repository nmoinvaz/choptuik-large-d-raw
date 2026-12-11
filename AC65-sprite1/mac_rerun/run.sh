#!/bin/bash
# Mac rerun of ac65's checks; from solver/harmony/nlw of the review worktree
S=SCRATCH
O=SPRITE_OUT
R=$S/r65; PY=VENV/bin/python
cd $S/w65/solver/harmony/nlw || exit 9
run() { name=$1; want=$2; shift 2; t0=$(date +%s); nice -n 10 "$@" > $R/$name.log 2>&1; rc=$?
  ok=BAD; [ $rc -eq $want ] && ok=OK; echo "$name rc $rc want $want $ok $(( $(date +%s)-t0 )) s" >> $R/summary.txt; }
: > $R/summary.txt
run symbolic 0 $PY nlw_symbolic.py
for m in lam eqn src lam1; do run symbolic_mut_$m 1 $PY nlw_symbolic.py --mutate=$m; done
run planted 0 $PY nlw_hierarchy.py planted --K 9 --N 100 --dps 400
for m in weight coef drop eps; do run planted_mut_$m 1 $PY nlw_hierarchy.py planted --K 9 --N 100 --dps 400 --mutate=$m; done
run order0 0 $PY nlw_hierarchy.py order0 --dps 200
run order0_mut_coef 1 $PY nlw_hierarchy.py order0 --dps 200 --mutate=coef
run diverge 0 $PY nlw_hierarchy.py diverge --dps 1000
run diverge_mut_weight 1 $PY nlw_hierarchy.py diverge --dps 1000 --mutate=weight
run residual 0 $PY nlw_hierarchy.py residual --K 9 --N 100 --dps 400
run residual_mut_drop 1 $PY nlw_hierarchy.py residual --K 9 --N 100 --dps 400 --mutate=drop
run hier_mac 0 $PY nlw_hierarchy.py run --K 40 --N 300 --dps 1000 --out $R/hier_K40_N300_dps1000_mac.json
run csv_mac 0 $PY nlw_hierarchy.py csv --in $R/hier_K40_N300_dps1000_mac.json --out $R/nlw_hierarchy_lambda_k_mac.csv
run compare 0 $PY nlw_series_compare.py --hier $O/hier_K40_N260_dps900.json --hier2 $R/hier_K40_N300_dps1000_mac.json
run compare_mut_lam1 1 $PY nlw_series_compare.py --hier $O/hier_K40_N260_dps900.json --mutate=lam1
run tail 0 $PY nlw_tail_check.py --hier $R/hier_K40_N300_dps1000_mac.json
run tail_mut_alpha 1 $PY nlw_tail_check.py --hier $R/hier_K40_N300_dps1000_mac.json --mutate=alpha
cmp $R/nlw_hierarchy_lambda_k_mac.csv data/nlw_hierarchy_lambda_k.csv > $R/csv_cmp.log 2>&1; echo "csv_cmp rc $? want 0" >> $R/summary.txt
echo "done $(date -u +%H:%M)" >> $R/summary.txt
