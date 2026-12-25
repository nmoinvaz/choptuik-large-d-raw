#!/bin/sh
# walk.sh LOG [fourth_low_walk.py args]
cd /Users/nathan/Source/out-1328s4
log=$1; shift
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/fourth_low_walk.py "$@" >> "$log" 2>&1
echo "exit $? $(date -u +%H:%M)" >> "$log"
