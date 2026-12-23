#!/bin/bash
# START OUT D EXTRA...: ladder_reduce on win2
export HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
O=D:/choptuik-1326c54-out; cd /d/choptuik-1326c55/hp || exit 1
a=$1 b=$2 d=$3; shift 3
exec C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe -u ladder_reduce.py $O/$a $O/$b.npz --D=$d "$@" > $O/$b.log 2>&1
