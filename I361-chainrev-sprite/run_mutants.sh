#!/bin/sh
cd ~/w361chainrev/solver/inner_conv
C=$HOME/out361chainrev/run/c5.json
for m in bound_div:B gam_small:A ref_shift:B v_flip:B chain_flat:CD gam_drop:D wt_one:D; do
  n=${m%%:*}; o=${m##*:}
  nice -n 10 ~/venv/bin/python chain_review_check.py $C 1/36 125 5 5 --Jc=175 --Mc=5 --dN=160 --d1=70 --only=$o --mutate=$n > $HOME/out361chainrev/run/crc_$n.log 2>&1
  echo "$n exit $?" >> $HOME/out361chainrev/run/crc_mutants.txt
done
