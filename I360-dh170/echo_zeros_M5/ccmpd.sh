#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 DOUBLE=1
cd /home/nathan/Source/out-360s5
n=$1; shift
timeout 3000 /home/nathan/Source/venv-m937/bin/python cc_mp.py "$@" $n >> cc/mp_$n.json 2>> cc/mp_$n.err; echo "$n rc $?" >> cc/rc_mp.log
