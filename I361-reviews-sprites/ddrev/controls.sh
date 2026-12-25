#!/bin/bash
cd ~/w361ddrev/solver/inner_conv; P=~/venv/bin/python; C=~/in361b/centre48_ns.json; O=~/out361ddrev
run() { name=$1; shift; "$@" > $O/ctl_$name.log 2>&1; echo "$name exit $? : $(grep -E 'split:|multidouble:|rounding:|compare (passes|FAILS)|chunks:' $O/ctl_$name.log | tr '\n' ' ' | cut -c1-260)" >> $O/controls.log; }
rm -f $O/controls.log
run split nice -n 10 $P review_second_dd.py split
run split_beta nice -n 10 $P review_second_dd.py split --mutate=beta
run md nice -n 10 $P review_second_dd.py md
run md_eps nice -n 10 $P review_second_dd.py md --mutate=eps
run rounding nice -n 10 $P review_second_dd.py rounding --n=200
for m in dfentry omegacol kappa; do
  run cmp_$m nice -n 10 $P review_second_dd.py compare $C --blk=30,21,20 --cols=40 --keep=$O/keep30 --mutate=$m &
done
wait
run cmp_base nice -n 10 $P review_second_dd.py compare $C --blk=30,21,20 --cols=40 --keep=$O/keep30
run chunks nice -n 10 $P review_second_dd.py chunks $C --blk=30,21,20
echo done >> $O/controls.log
