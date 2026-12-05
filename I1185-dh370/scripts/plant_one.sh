#!/bin/bash
# plant_one.sh TREE LABEL: K = 22 plants stage and plants-check on main's stored data with three plant records dropped
# (REFIT P-ARC wt=0.9900, P-ARC wt=1.0000, REFIT P-ARC wt=1.0000), run by TREE's code. Output: ~/Source/i1185-dh370-work/one_LABEL/
TREE=$1; LABEL=$2; K=22
PY=~/Source/venv-1169/bin/python
W=~/Source/i1185-dh370-work/one_$LABEL; D=$W/data
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
IA=$TREE/solver/inner_amp; M=~/Source/choptuik-1185m/solver/inner_amp
rm -rf $W; mkdir -p $D
for s in scan45J1250 scan45J1500; do ln -s $IA/$s $D/$s; done
cp $M/planted_results_k$K.jsonl $M/planted_checks_k$K.json $D/
$PY - $D $K <<'PYEOF'
import json, sys
d, K = sys.argv[1:3]
c = json.load(open(f"{d}/planted_checks_k{K}.json"))
c.pop(f"K{K} plants check", None)
json.dump(c, open(f"{d}/planted_checks_k{K}.json", "w"), indent=1)
p = f"{d}/planted_results_k{K}.jsonl"
drop = ("REFIT P-ARC wt=0.9900", "P-ARC wt=1.0000", "REFIT P-ARC wt=1.0000")
lines = [l for l in open(p) if l.strip()]
keep = [l for l in lines if json.loads(l)["name"] not in drop]
open(p, "w").writelines(keep)
print(f"dropped {len(lines) - len(keep)} records")
PYEOF
cd $IA && nice -n 10 $PY planted_k$K.py plants --data $D --scratch $W/scratch > $W/plants.out 2>&1; echo "plants exit $?" >> $W/plants.out
nice -n 10 $PY planted_k$K.py plants-check --data $D --scratch $W/scratch > $W/check.out 2>&1; echo "check exit $?" >> $W/check.out
$PY - $D $K <<'PYEOF'
import json, sys
d, K = sys.argv[1:3]
c = json.load(open(f"{d}/planted_checks_k{K}.json"))[f"K{K} plants check"]
print("repro_worst", c["repro_worst"])
PYEOF
