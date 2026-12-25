#!/bin/zsh
PY=~/venv/bin/python; MC=~/w361ehh/solver/inner_conv/mode_cut.py; CE=~/in361b/centre_36_m131.json; export OMP_NUM_THREADS=1
nice -n 10 $PY $MC blocks $CE cache/new_G.npz --J=120 --J0s=68,72,80 --old=/dev/null --out=cache/blocks_cert.csv > cache/blocks_cert.log 2>&1; echo "exit $?" >> cache/blocks_cert.log
nice -n 10 $PY $MC blocks $CE cache/old_D.npz --J=120 --J0s=40,48,56,64 --old=$HOME/w361ehh/solver/inner_conv/data/mode_tail.csv --out=cache/blocks.csv > cache/blocks.log 2>&1; echo "exit $?" >> cache/blocks.log
