#!/bin/zsh
PY=~/venv/bin/python; MC=~/w361ehh/solver/inner_conv/mode_cut.py; CE=~/in361b/centre_36_m131.json; export OMP_NUM_THREADS=1
run() { echo "## $*"; nice -n 10 $PY $MC "$@" > /tmp/ctl2.out 2>&1; e=$?; tail -n 1 /tmp/ctl2.out | cut -c1-200; echo "exit $e"; }
run selftest
run selftest --mutate=shrink
run selftest --mutate=nosuper
run check $CE
run check $CE --mutate=wrongb
run rescheck $CE
run rescheck $CE --mutate=halve
run plant $CE --J=80 --N=60
run plant $CE --J=80 --N=60 --mutate=noresolvent
run blocks $CE cache/old_D.npz --J=120 --J0s=48,64 --old=$HOME/w361ehh/solver/inner_conv/data/mode_tail.csv
run blocks $CE cache/old_D.npz --J=120 --J0s=48,64 --old=$HOME/w361ehh/solver/inner_conv/data/mode_tail.csv --mutate=shrink
run blocks $CE cache/old_D.npz --J=120 --J0s=48,64 --old=$HOME/w361ehh/solver/inner_conv/data/mode_tail.csv --mutate=nosuper
echo "## done"
