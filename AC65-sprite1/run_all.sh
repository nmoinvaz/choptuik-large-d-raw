#!/bin/bash
# Final record: every documented command, run from solver/harmony/nlw, with exit code and wall time. Output: ~/outac65/run_all.txt
source ~/venv/bin/activate
cd ~/wac65/solver/harmony/nlw || exit 1
O=~/outac65
LOG=$O/run_all.txt
: > $LOG
H1=$O/hier_K40_N260_dps900.json; H2=$O/hier_K40_N300_dps1000.json
run() {  # name, expected exit, command...
  local name="$1" want="$2"; shift 2
  local t0=$(date +%s)
  nice -n 10 "$@" > $O/final_$name.txt 2>&1
  local rc=$? t1=$(date +%s)
  echo "[$name] exit $rc (expected $want) $((t1-t0)) s : $*" >> $LOG
  [ "$rc" == "$want" ] || echo "   *** UNEXPECTED EXIT CODE ***" >> $LOG
}
run symbolic 0 python3 -I nlw_symbolic.py
for m in lam eqn src lam1; do run symbolic_mutate_$m 1 python3 -I nlw_symbolic.py --mutate=$m; done
run planted 0 python3 -I nlw_hierarchy.py planted --K 9 --N 100 --dps 400
for m in weight coef drop eps; do run planted_mutate_$m 1 python3 -I nlw_hierarchy.py planted --K 9 --N 100 --dps 400 --mutate=$m; done
run order0 0 python3 -I nlw_hierarchy.py order0 --dps 200
run order0_mutate_coef 1 python3 -I nlw_hierarchy.py order0 --dps 200 --mutate=coef
run run_K9 0 python3 -I nlw_hierarchy.py run --K 9 --N 100 --dps 400 --out $O/final_hier_K9.json
run diverge 0 python3 -I nlw_hierarchy.py diverge --dps 1000
run diverge_mutate_weight 1 python3 -I nlw_hierarchy.py diverge --dps 1000 --mutate=weight
run residual 0 python3 -I nlw_hierarchy.py residual --K 9 --N 100 --dps 400
for m in weight drop eps; do run residual_mutate_$m 1 python3 -I nlw_hierarchy.py residual --K 9 --N 100 --dps 400 --mutate=$m; done
run compare 0 python3 -I nlw_series_compare.py --hier $H1 --hier2 $H2
run compare_mutate_lam1 1 python3 -I nlw_series_compare.py --hier $H1 --mutate=lam1
run tail 0 python3 -I nlw_tail_check.py --hier $H2
run tail_mutate_alpha 1 python3 -I nlw_tail_check.py --hier $H2 --mutate=alpha
run run_K40_final 0 python3 -I nlw_hierarchy.py run --K 40 --N 260 --dps 900 --out $O/final_hier_K40_N260_dps900.json
python3 -I - <<'PY' >> $LOG 2>&1
import json, mpmath as mp
mp.mp.dps = 900
a = json.load(open('/home/sprite/outac65/hier_K40_N260_dps900.json'))['lam']; b = json.load(open('/home/sprite/outac65/final_hier_K40_N260_dps900.json'))['lam']
print('final K=40 rerun identical to the earlier run, all 41 lam_k strings:', a == b)
PY
echo DONE >> $LOG
