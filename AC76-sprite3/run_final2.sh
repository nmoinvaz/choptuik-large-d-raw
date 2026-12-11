#!/bin/bash
# Second batch of the final record (d -> infinity analysis, collocation). Run from ~/wac76.
cd ~/wac76
PY="nice -n 10 $HOME/venv/bin/python -I"
NL=solver/harmony/nlw
OUT=$HOME/outac76/final
RAW=$HOME/outac76/raw
run() {
  name=$1; want=$2; shift 2
  echo "### $name :: $*" > $OUT/$name.log
  date -u '+start %Y-%m-%d %H:%M:%S' >> $OUT/$name.log
  "$@" >> $OUT/$name.log 2>&1; rc=$?
  date -u '+end   %Y-%m-%d %H:%M:%S' >> $OUT/$name.log
  echo "exit code $rc (expected $want)" >> $OUT/$name.log
  echo "$name exit=$rc expected=$want"
}
run dinf_check             0 $PY $NL/nlw_dinf_check.py
run dinf_check_mutate      1 $PY $NL/nlw_dinf_check.py --mutate=weight
run largeD_fit_highorder   0 $PY $NL/nlw_largeD.py fit --in $RAW/largeD_roots.jsonl --ks 6,7,8,9,10,11,12 --dmins 20,25,30 --dps 150
run largeD_fit_logs1       0 $PY $NL/nlw_largeD.py fit --in $RAW/largeD_roots.jsonl --ks 5,6 --dmins 20 --logs 1 --dps 120
run largeD_fit_logs2       0 $PY $NL/nlw_largeD.py fit --in $RAW/largeD_roots.jsonl --ks 5,6 --dmins 20 --logs 2 --dps 120
run largeD_eigfun          0 $PY $NL/nlw_largeD.py eigfun --in $RAW/largeD_roots.jsonl
for dl in "7 0" "7 1" "7 2"; do set -- $dl; run cheb_d$1_l$2 0 $PY $NL/nlw_cheb.py $1 $2 100; done
run cheb_d7_kappa1.01      0 $PY $NL/nlw_cheb.py 7 0 100 --kappa=1.01
run cheb_d7_kappa-1        0 $PY $NL/nlw_cheb.py 7 0 100 --kappa=-1
for d in 5 6 7 8 9 10 11 12; do run cheb_lamstar_d$d 0 $PY $NL/nlw_cheb.py $d 0 110; done
for M in 60 90 130; do run cheb_towers_d12_M$M 0 $PY $NL/nlw_cheb.py 12 0 $M --count-upper; done
for d in 5 6 7 8 9; do for M in 80 140; do run cheb_ellscan_d${d}_M$M 0 $PY $NL/nlw_cheb.py $d 2 $M --scan=30; done; done
echo ALL DONE
