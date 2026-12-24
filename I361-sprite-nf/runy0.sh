#!/bin/zsh
cd ~/out361nf/runs
S=/home/sprite/w361nf/solver/inner_conv/nk_finite_second.py
( ulimit -v 8700000; nice -n 10 ~/venv/bin/python $S estimate lad_M25_J40.npy 25 40 72 29 0.05 64 25 ) > est_64_25.log 2>&1; echo "exit $?" >> est_64_25.log
( ulimit -v 8700000; nice -n 10 ~/venv/bin/python $S estimate lad_M15_J56.npy 15 56 76 29 0.05 64 15 ) > est_64_15_J56.log 2>&1; echo "exit $?" >> est_64_15_J56.log
