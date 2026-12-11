#!/bin/bash
cd ~/wac25 && source ~/venv/bin/activate
for d in 6.875 6.9375; do
  echo "== winding count, d=$d, 30 digits N=80, seeded from the sweep"
  A=$(python - <<PY
import json
for l in open('/home/sprite/outac25/run80/all80.jsonl'):
    r=json.loads(l)
    if r['label']=='f1' and r['d']=='$d': print(r['a'][:28], r['b'][:28], r['lambda1'][:28])
PY
)
  set -- $A
  nice -n 10 python solver/harmony/magnetism/wavemap_ss.py 30 80 --d=$d --wind --only=f1 --seed=$1,$2,$3 | grep -E "winding|FAILED"
  echo "exit ${PIPESTATUS[0]}"
done
