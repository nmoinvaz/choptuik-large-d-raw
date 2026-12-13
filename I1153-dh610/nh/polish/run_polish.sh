#!/bin/bash
# t5's polish test (hc 17:42 UTC 13 Dec 2026): a plain Newton call, no --junk, from junk B. 8 threads, nice 10, beside the walk.
# systemd-run --user --unit=i1153polish bash run_polish.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh
P=$R/polish/D3.0184
PY=$HOME/Source/venv-1153/bin/python3
export PYTHONPATH=$HOME/Source/scratch1153/overlay
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC polish start, rev $(git rev-parse --short=8 HEAD), 8 threads" >> $P/run.out
nice -n 10 $PY -u i1153/pilot.py $R/junk/B/junkB_D3.0184_M384.npz $P --tag pol30184 --threads 8 --tol 1e-26 --min_cut 2 --it_max 3 >> $P/run.out 2>&1
echo "$(date -u '+%F %T') UTC polish end rc $?" >> $P/run.out
