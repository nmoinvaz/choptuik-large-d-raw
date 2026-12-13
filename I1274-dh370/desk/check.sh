#!/bin/bash
# check.sh TAG STATE SIGMA FOLDER: chart check and its --mutate=chart control, one after the other
source ~/Source/venv-1274/bin/activate
cd ~/Source/choptuik-1274
TAG=$1; ST=$2; SG=$3; F=$4
for m in "" "--mutate=chart"; do
  n=check${m:+_control}
  date -u "+%F %T $n start"
  nice -n 10 python3 hp/i1274/rii.py $F/$n.jsonl $ST --sigma $SG --tilt --check_only --threads 6 $m > $F/$n.log 2>&1
  echo "$n exit $?"; date -u '+%F %T end'
done
