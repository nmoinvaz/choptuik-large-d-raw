#!/bin/bash
# #1153: jac_diag at one state of the failed D 3.015 step (gmres 0, 5 threads, nice 10). Run as:
#   systemd-run --user --unit=<unit> bash run_jac_diag.sh STATE.npz TAG
set -u
R=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/m317/D3.015
O=$R/diag
mkdir -p $O
cd $HOME/Source/choptuik-1153-renode/hp && source ~/Source/venv-1153/bin/activate
nice -n 10 python3 i1153/jac_diag.py $1 $O --A 1.45e-3 --threads 5 --gmres 0 --tag $2 > $O/$2.out 2>&1
echo $? > $O/$2.rc
