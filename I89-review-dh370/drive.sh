#!/bin/bash
# drive.sh LOG PROGRAM ARGS...: one run at nice 10, one thread, with time -v and the exit code
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
log=/home/nathan/Source/out-89rev/logs/$1.log; shift
cd /home/nathan/Source/choptuik-89rev/solver/inner_conv || exit 1
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') args $*" > "$log"
nice -n 10 /usr/bin/time -v /home/nathan/Source/venv-1326m/bin/python -u "$@" >> "$log" 2>&1
echo "exit $?" >> "$log"
echo "end $(date -u '+%Y-%m-%d %H:%M:%S')" >> "$log"
