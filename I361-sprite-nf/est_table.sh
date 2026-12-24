#!/bin/zsh
cd ~/out361nf/runs
S=/home/sprite/w361nf/solver/inner_conv/nk_finite_second.py
P=~/venv/bin/python
C=lad_M25_J40.npy
run() { ( ulimit -v 8500000; nice -n 10 $P $S estimate $C 25 40 "$@" ) >> est_table.log 2>&1; echo "exit $?" >> est_table.log; echo "-----" >> est_table.log; }
rm -f est_table.log
run 44 29 0.05 32 15
run 52 29 0.05 40 15
run 60 29 0.05 48 15
run 68 29 0.05 56 15
run 52 29 0.05 40 21
run 68 29 0.05 56 21
run 52 29 0.04 40 15
run 52 29 0.06 40 15
( ulimit -v 8500000; nice -n 10 $P $S estimate $C 25 40 52 29 0.05 40 15 --mutate=inverse ) > est_mut_inverse.log 2>&1; echo "exit $?" >> est_mut_inverse.log
( ulimit -v 8500000; nice -n 10 $P $S estimate $C 25 40 52 29 0.05 40 15 --mutate=omega ) > est_mut_omega.log 2>&1; echo "exit $?" >> est_mut_omega.log
