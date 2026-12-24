#!/bin/bash
# runcut.sh M [Mb] [extra args...]: nk_point.py --cut=M from ~/out361cutrev/in/START_M<M>.npz, log in logs/cut_M<M><tag>.log
M=$1; Mb=${2:-$1}; shift; shift; TAG=${TAG:-}
cd ~/w361cutrev/solver/inner_conv
( ulimit -v 3000000; nice -n 10 ~/venv/bin/python nk_point.py ~/out361cutrev/in/START_M$M.npz inf 60 $Mb --Jc=130 --Mc=$M --cut=$M --M2=${M2:-$M} --rho=41/1024 --goal=1e-20 "$@" > ~/out361cutrev/logs/cut_M$M$TAG.log 2>&1; echo "exit $?" >> ~/out361cutrev/logs/cut_M$M$TAG.log )
