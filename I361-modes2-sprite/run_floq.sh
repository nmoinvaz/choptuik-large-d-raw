#!/bin/bash
# usage: run_floq.sh J N K [extra args]   (log in res2/)
J=$1; N=$2; K=$3; shift 3
cd ~/w361modes2
ulimit -v 4500000
OPENBLAS_NUM_THREADS=1 nice -n 10 ~/venv/bin/python solver/inner_conv/mode_second.py ~/out361modes2/data/inf130.json floquet --J=$J --N=$N --K=$K --NU=70 --eps=1.3e-14 --out=$HOME/out361modes2/res2 "$@" > ~/out361modes2/res2/floquet_J${J}_N${N}_K${K}$(for a in "$@"; do echo -n "_${a#--}"; done).log 2>&1
echo "exit $?" >> ~/out361modes2/res2/exits.txt
