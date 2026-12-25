#!/bin/bash
# drive.sh LOG ARGS...: one run of the program of b1e7dc032 at low priority, one thread, with time -l and the exit code
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=/Users/nathan/Source/choptuik-361box3/solver/inner_conv PYTHONDONTWRITEBYTECODE=1
O=/Users/nathan/Source/out-361low2
log=$O/logs/$1.log; shift
cd /Users/nathan/Source/choptuik-361box3/solver/inner_conv || exit 1
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') args $*" > "$log"
nice -n 10 /usr/bin/time -l /Users/nathan/Source/venv-360n/bin/python -u $O/old_program/nk_box_second.py "$@" >> "$log" 2>&1
echo "exit $?" >> "$log"
echo "end $(date -u '+%Y-%m-%d %H:%M:%S')" >> "$log"
