#!/bin/bash
# usage: chainrun.sh LOGFILE log_chain.py-args...   (runs in the log folder; 6 threads, 14 GB virtual limit; T = timeout in seconds)
cd /home/nathan/Source/out-1326s5low/log || exit 2
export PYTHONPATH=/home/nathan/Source/md-107a-site; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
ulimit -v 14000000
L=$1; shift
/usr/bin/time -v nice -n 8 timeout ${T:-7200} /home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-1326log/solver/inner_conv/log_chain.py "$@" > "$L" 2>&1
echo "exit $?" >> "$L"
