#!/bin/bash
# pfull.sh TREE LABEL K: the plants stage of planted_kK.py (K = 19..22) with all 51 plant records dropped (N0 and ring records kept), under
# float64_audit.py. K = 19 runs with --nodes scan41J1250. Output: k6/LABEL/pfull_kK/{plants.json,plants.log,plants.out,data}
TREE=$1; LABEL=$2; K=$3
PY=~/Source/venv-1169/bin/python
W=~/Source/i1185d-dh370-work/stages/$LABEL/pfull_k$K
trash() { mkdir -p ~/.local/share/Trash/files; [ -e "$1" ] && mv "$1" ~/.local/share/Trash/files/"$(basename "$1")".$$.$RANDOM; true; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
IA=$TREE/solver/inner_amp
EXTRA=
case $K in 19) SC="scan39J1000 scan39J1250 scan41J1250 scan41J1500"; EXTRA="--nodes scan41J1250";; 20) SC="scan41J1250 scan41J1500";;
  21) SC="scan43J1250 scan43J1500";; 22) SC="scan45J1250 scan45J1500";; esac
mkdir -p $W; D=$W/data; trash $D; mkdir -p $D
for s in $SC; do ln -s $IA/$s $D/$s; done
cp $IA/planted_results_k$K.jsonl $IA/planted_checks_k$K.json $D/
[ -f $IA/planted_noise_k$K.jsonl ] && cp $IA/planted_noise_k$K.jsonl $D/
$PY - $D $K <<'PYEOF'
import json, sys
d, K = sys.argv[1:3]
c = json.load(open(f"{d}/planted_checks_k{K}.json"))
for k in [k for k in c if k.startswith(f"K{K} plant")]:
    print("drop check", k)
    c.pop(k)
json.dump(c, open(f"{d}/planted_checks_k{K}.json", "w"), indent=1)
p = f"{d}/planted_results_k{K}.jsonl"
lines = [l for l in open(p) if l.strip()]
keep = [l for l in lines if json.loads(l)["name"].startswith(("N0", "C13", "C14", "C15", "C16", "C17", "C18", "C19", "C20", "C21", "C22"))]
open(p, "w").writelines(keep)
print(f"dropped {len(lines) - len(keep)} of {len(lines)} records")
PYEOF
T0=$(date +%s)
( cd $IA && nice -n 10 $PY $TREE/solver/proof/float64_audit.py --json=$W/plants.json --log=$W/plants.log planted_k$K.py plants $EXTRA --data $D --scratch $W/scratch > $W/plants.out 2>&1; echo "exit $? seconds $(( $(date +%s) - T0 ))" >> $W/plants.out )
tail -1 $W/plants.out
trash $W/scratch
