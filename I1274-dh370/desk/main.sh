#!/bin/bash
# main.sh TAG STATE SIGMA FOLDER
source ~/Source/venv-1274/bin/activate
cd ~/Source/choptuik-1274
TAG=$1; ST=$2; SG=$3; F=$4
date -u '+%F %T main start'
/usr/bin/time -v nice -n 10 timeout 48h python3 hp/i1274/rii.py $F/run.jsonl $ST --sigma $SG --tilt --storage block --max_it 16 --tol 1e-15 --newton 1 --compare --save $F/${TAG}_newton.npz --threads 6 > $F/run.log 2>&1
echo "main exit $?"; date -u '+%F %T main end'
