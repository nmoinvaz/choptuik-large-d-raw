#!/bin/sh
cd ~/w361chainrev/solver/inner_conv; R=$HOME/out361chainrev/run
rm -f $R/final2.txt
run() { n=$1; shift; nice -n 10 ~/venv/bin/python chain_review_check.py "$@" > $R/f2_$n.log 2>&1; echo "$n exit $?" >> $R/final2.txt; }
run M5 $R/c5.json 1/36 125 5 5 --Jc=175 --Mc=5 --dN=160 --d1=70
run M3 $R/c3.json 1/34 150 3 3 --Jc=200 --Mc=3 --dN=180 --d1=70
run M7 $R/c7.json 1/36 125 7 7 --Jc=175 --Mc=7 --dN=160 --d1=70
run third $R/c_third.json 1/38 180 3 3 --Jc=230 --Mc=3 --dN=180 --d1=70 --only=D
for m in bound_div:B gam_small:A ref_shift:B v_flip:B chain_flat:CD gam_drop:D wt_one:D; do
  n=${m%%:*}; o=${m##*:}
  run mut_$n $R/c5.json 1/36 125 5 5 --Jc=175 --Mc=5 --dN=160 --d1=70 --only=$o --mutate=$n
done
