#!/bin/bash
# PLAN_XI.md amendment 1: loop_mono.py, the planted free model first, then the real rows at D 1000 and 4000
{
O=/Users/nathan/Source/choptuik-large-d-raw/I1154-mm5/stored
cd /Users/nathan/Source/choptuik-i1154/hp/trackb2 || exit 1
one() { name=$1; shift
  { date -u '+%Y-%m-%d %H:%M start'; echo "loop_mono.py at $(git rev-parse --short HEAD): $*"
    nice -n 10 timeout 7200 /Users/nathan/venv-314/bin/python -u loop_mono.py "$@"; echo "exit $?"
    date -u '+%Y-%m-%d %H:%M end'; } > "$O/$name.log" 2>&1; }
one loop_free --model=free --half=1 --nseg=96 --out=$O/loop_free.json
one loop_D1000 --start=$O/start_M8_D1000.json --ra=5.1 --s=3.3325,4.5731 --rho=0.15 --half=1 --nseg=96 --out=$O/loop_D1000.json
one loop_D4000 --start=$O/start_M8_D4000.json --ra=10.2 --s=6.7822,9.0895 --rho=0.30 --half=1 --nseg=96 --out=$O/loop_D4000.json
exit
}
