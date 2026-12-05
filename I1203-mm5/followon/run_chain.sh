#!/bin/bash
# step 1 of a follow-on D: the mapped chain from the stored uniform state, one M' at a time, each from the previous state (the pilot's order).
# A solve that does not converge ends the chain (S1). Arguments: PARAMS OUT_DIR. Env THREADS (default 6).
. $1; O=$2; THREADS=${THREADS:-6}
cd ~/Source/choptuik-i1203/hp
P=~/venv-i1157/bin/python
mkdir -p $O/step1 $O/states
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC  $TAG source $SRC L $L s0 $S0 chain $MPS"
src=$SRC
for Mp in $MPS; do
  t=$(date +%s)
  nice -n 10 $P -u tau_map_gain.py solve $src --pairs $L:$Mp --s0 $S0 --states $O/states --out $O/step1/solve.jsonl --threads $THREADS
  rc=$?
  echo "solve M' $Mp rc $rc $(( $(date +%s) - t )) s $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
  [ $rc -ne 0 ] && { echo "job rc $rc (S1)"; exit $rc; }
  src=$(jq -r --argjson m $Mp 'select(.converged==true and .Mp==$m) | .saved' $O/step1/solve.jsonl | tail -1)
  [ -f "$src" ] || { echo "job rc 9: M' $Mp state not saved"; exit 9; }
done
echo "job rc 0 $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
