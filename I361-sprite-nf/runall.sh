#!/bin/zsh
cd ~/out361nf/runs
D=/home/sprite/w361nf/solver/inner_conv
P=~/venv/bin/python
date -u > runall_start.txt
( ulimit -v 4500000; nice -n 10 $P $D/nk_finite_second_eqs.py ) > eqs.log 2>&1; echo "exit $?" >> eqs.log
for m in e1 c; do ( ulimit -v 4500000; nice -n 10 $P $D/nk_finite_second_eqs.py --mutate=$m ) > eqs_mut_$m.log 2>&1; echo "exit $?" >> eqs_mut_$m.log; done
( ulimit -v 7000000; nice -n 10 $P $D/nk_finite_second.py start start_J24_M15.npy ) > start.log 2>&1; echo "exit $?" >> start.log
( ulimit -v 7000000; nice -n 10 $P $D/nk_finite_second.py ladder start_J24_M15.npy 15 24 lad 15,36 15,48 15,56 21,40 25,40 ) > ladder.log 2>&1; echo "exit $?" >> ladder.log
for m in c_exp e_E; do
 ( ulimit -v 7000000; nice -n 10 $P $D/nk_finite_second.py ladder start_J24_M15.npy 15 24 mut_$m 15,36 21,40 25,40 --mutate=$m ) > ladder_mut_$m.log 2>&1; echo "exit $?" >> ladder_mut_$m.log
done
E="$P $D/nk_finite_second.py estimate lad_M25_J40.npy 25 40"
rm -f est_table.log
run() { ( ulimit -v 8500000; nice -n 10 ${=E} "$@" ) >> est_table.log 2>&1; echo "exit $?" >> est_table.log; echo "-----" >> est_table.log; }
run 44 29 0.05 32 15
run 52 29 0.05 40 15
run 60 29 0.05 48 15
run 68 29 0.05 56 15
run 52 29 0.05 40 21
run 68 29 0.05 56 21
run 52 29 0.04 40 15
run 52 29 0.06 40 15
for m in none inverse omega; do
  if [ $m = none ]; then X=""; else X="--mutate=$m"; fi
  ( ulimit -v 8500000; nice -n 10 ${=E} 52 29 0.05 40 15 --integrity $X ) > est_ctrl_$m.log 2>&1; echo "exit $?" >> est_ctrl_$m.log
done
date -u > runall_end.txt
