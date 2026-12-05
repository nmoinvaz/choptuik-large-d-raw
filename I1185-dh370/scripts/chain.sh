#!/bin/bash
# chain.sh TREE LABEL K [STAGE...]: each stage of planted_kK.py under float64_audit.py, in a scratch copy of the
# data with that stage's stored work removed. Output: ~/Source/i1185-dh370-work/LABEL/kK/STAGE.{json,log,out}
TREE=$1; LABEL=$2; K=$3; shift 3
STAGES=${@:-"converge plants plants-check real ring calib recomplete project combine table"}
PY=~/Source/venv-1169/bin/python
W=~/Source/i1185-dh370-work/$LABEL/k$K
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
IA=$TREE/solver/inner_amp
case $K in 22) SC="scan45J1250 scan45J1500"; RING=C21-;; 21) SC="scan43J1250 scan43J1500"; RING=C20-;; 20) SC="scan41J1250 scan41J1500"; RING=C19-;; esac
mkdir -p $W
for st in $STAGES; do
  D=$W/data_$st; rm -rf $D; mkdir -p $D
  for s in $SC; do ln -s $IA/$s $D/$s; done
  cp $IA/planted_results_k$K.jsonl $IA/planted_checks_k$K.json $D/
  $PY - $D $K $st $RING <<'PYEOF'
import json, sys
d, K, st, ring = sys.argv[1:5]
key = {"converge": "converge", "plants-check": "plants check", "real": "real", "ring": "ring test", "calib": "calib",
       "recomplete": "recomplete", "project": "project", "combine": "combine"}.get(st)
c = json.load(open(f"{d}/planted_checks_k{K}.json"))
if key:
    c.pop(f"K{K} {key}")
json.dump(c, open(f"{d}/planted_checks_k{K}.json", "w"), indent=1)
drop = {"plants": lambda n: n in ("C-EXP", "P-ARC wt=1.0000", "REFIT P-ARC wt=1.0000"),
        "real": lambda n: n.startswith("N0 "),
        "ring": lambda n: n.startswith(ring)}.get(st, lambda n: False)
p = f"{d}/planted_results_k{K}.jsonl"
lines = [l for l in open(p) if l.strip()]
keep = [l for l in lines if not drop(json.loads(l)["name"])]
open(p, "w").writelines(keep)
print(f"{st}: dropped {len(lines) - len(keep)} records, key {key}")
PYEOF
  T0=$(date +%s)
  ( cd $IA && nice -n 10 $PY $TREE/solver/proof/float64_audit.py --json=$W/$st.json --log=$W/$st.log planted_k$K.py $st --data $D --scratch $W/scratch_$st > $W/$st.out 2>&1; echo "exit $? seconds $(( $(date +%s) - T0 ))" >> $W/$st.out )
  tail -1 $W/$st.out
  rm -rf $W/scratch_$st
done
