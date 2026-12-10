#!/bin/bash
# #1153: jac_diag at one state (gmres 0, 5 threads, nice 10). Run as:
#   systemd-run --user --unit=<unit> bash run_jac_diag2.sh STATE.npz OUT_DIR TAG
set -u
O=$2
mkdir -p $O
cd $HOME/Source/choptuik-1153-renode/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/jac_diag.py $1 $O --A 1.45e-3 --threads 5 --gmres 0 --tag $3 > $O/$3.out 2>&1
echo $? > $O/$3.rc
