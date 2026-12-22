#!/bin/bash
set -u
O=$HOME/Source/i1302-carry-out
cd $HOME/Source/choptuik-carry/hp || exit 1
echo "$(date -u '+%F %T') code $(git rev-parse --short=8 HEAD) load $(cut -d' ' -f1-3 /proc/loadavg)" >> $O/run.log
nice -n 10 timeout 10h $HOME/Source/venv-m937/bin/python -u i1302/lu_carry.py --walk $O/walk --base 205 --targets 204,203,201,199 --out $O/carry.csv --threads 4 >> $O/run.log 2>&1
echo "$(date -u '+%F %T') end rc $?" >> $O/run.log
