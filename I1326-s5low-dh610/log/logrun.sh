#!/bin/bash
# usage: logrun.sh LOGFILE log_colloc.py-args...   (runs in the log folder; paths are relative to it)
cd /home/nathan/Source/out-1326s5low/log || exit 2
export RAYON_NUM_THREADS=3 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
ulimit -v 20000000
L=$1; shift
/usr/bin/time -v nice -n 8 timeout ${T:-2400} /home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-1326log/solver/inner_conv/log_colloc.py "$@" > "$L" 2>&1
echo "exit $?" >> "$L"
