#!/bin/bash
# NAME STATES DS KFS EXTRA...: a walk at M 32 into walk32/NAME; NAME is a folder and STATES are names in it
export HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
O=D:/choptuik-1326c54-out; cd /d/choptuik-1326c57/hp || exit 1
n=$1 s=$2 d=$3 k=$4; shift 4
st=$(echo "$s" | sed "s#\([^,]*\)#$O/walk32/$n/\1.npz#g")
exec C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe -u ladder_reduce.py walk $O/walk32/$n --states=$st --D=$d --kf=$k --threads=4 "$@" >> $O/walk32/$n.log 2>&1
