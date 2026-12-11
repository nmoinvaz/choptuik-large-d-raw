#!/bin/bash
# Final record: every acceptance command and control, with its exit code. Run from ~/wac76.
cd ~/wac76
PY="nice -n 10 $HOME/venv/bin/python -I"
NL=solver/harmony/nlw
OUT=$HOME/outac76/final
run() {  # name, expected-exit, command...
  name=$1; want=$2; shift 2
  echo "### $name :: $*" > $OUT/$name.log
  date -u '+start %Y-%m-%d %H:%M:%S' >> $OUT/$name.log
  "$@" >> $OUT/$name.log 2>&1; rc=$?
  date -u '+end   %Y-%m-%d %H:%M:%S' >> $OUT/$name.log
  echo "exit code $rc (expected $want)" >> $OUT/$name.log
  echo "$name exit=$rc expected=$want"
}
run planted_fit            0 $PY $NL/nlw_largeD.py planted
run d7_check               0 $PY $NL/nlw_checks.py check
run mutate_coef_check      1 $PY $NL/nlw_checks.py check --fast --mutate=coef
run mutate_sign_check      1 $PY $NL/nlw_checks.py check --fast --mutate=sign
run selftest               0 $PY $NL/nlw_checks.py selftest
run largeD_fit             0 $PY $NL/nlw_largeD.py fit --in $HOME/outac76/raw/largeD_roots.jsonl
for d in 5 6 7 8 9 10 11 12; do
  run modes_d${d}_l0_lam1  0 $PY $NL/nlw_ss.py modes --d $d --ell 0 --lam 1 --dps 40 --N 400
  run modes_d${d}_l1_lam1  0 $PY $NL/nlw_ss.py modes --d $d --ell 1 --lam 1 --dps 40 --N 400
  run modes_d${d}_l1_lam0  0 $PY $NL/nlw_ss.py modes --d $d --ell 1 --lam 0 --dps 40 --N 400
  run root_d${d}_lamstar   0 $PY $NL/nlw_ss.py root --d $d --ell 0 --guess $(python3 -c "print({5:4.37,6:3.395,7:3.0,8:2.782,9:2.643,10:2.546,11:2.475,12:2.420}[$d])") --dps 50 --N 400
done
run modes_d7_mutate_coef   1 $PY $NL/nlw_ss.py modes --d 7 --ell 0 --lam 1 --dps 40 --N 260 --mutate coef
run modes_d7_mutate_sign   1 $PY $NL/nlw_ss.py modes --d 7 --ell 0 --lam 1 --dps 40 --N 260 --mutate sign
run modes_d9_not_exact_lam2 1 $PY $NL/nlw_ss.py modes --d 9 --ell 0 --lam 2 --dps 40 --N 400
for m in sign coef; do for ell in 0 1; do
  run count_d7_l${ell}_mutate_${m} 0 $PY $NL/nlw_ss.py count --d 7 --ell $ell --dps 40 --N 260 --re0 0.02 --re1 20 --im 20 --mutate $m
done; done
for ell in 0 1 2; do
  run count_d7_l${ell}_closed_halfplane 0 $PY $NL/nlw_ss.py count --d 7 --ell $ell --dps 40 --N 260 --re0 -0.2 --re1 20 --im 20
done
echo ALL DONE
