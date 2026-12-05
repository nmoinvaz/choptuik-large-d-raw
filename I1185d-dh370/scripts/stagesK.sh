#!/bin/bash
# chainK.sh TREE LABEL K [STAGE...]: each stage of planted_kK.py (K = 19..22) under float64_audit.py, in a scratch copy of the data with
# that stage's stored work removed. K = 19 runs with --nodes scan41J1250, as its stored files do. Output: W/LABEL/kK/STAGE.{json,log,out}
TREE=$1; LABEL=$2; K=$3; shift 3
STAGES=${@:-"converge plants plants-check real ring calib recomplete project combine table"}
PY=~/Source/venv-1169/bin/python
trash() { mkdir -p ~/.local/share/Trash/files; [ -e "$1" ] && mv "$1" ~/.local/share/Trash/files/"$(basename "$1")".$$.$RANDOM; true; }
W=~/Source/i1185d-dh370-work/stages/$LABEL/k$K
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
IA=$TREE/solver/inner_amp
EXTRA=
case $K in 19) SC="scan39J1000 scan39J1250 scan41J1250 scan41J1500"; RING=C18-; EXTRA="--nodes scan41J1250";; 20) SC="scan41J1250 scan41J1500"; RING=C19-;;
  21) SC="scan43J1250 scan43J1500"; RING=C20-;; 22) SC="scan45J1250 scan45J1500"; RING=C21-;; esac
mkdir -p $W
for st in $STAGES; do
  D=$W/data_$st; trash $D; mkdir -p $D
  for s in $SC; do ln -s $IA/$s $D/$s; done
  cp $IA/planted_results_k$K.jsonl $IA/planted_checks_k$K.json $D/
  [ -f $IA/planted_noise_k$K.jsonl ] && cp $IA/planted_noise_k$K.jsonl $D/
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
  ( cd $IA && nice -n 10 $PY $TREE/solver/proof/float64_audit.py --json=$W/$st.json --log=$W/$st.log planted_k$K.py $st $EXTRA --data $D --scratch $W/scratch_$st > $W/$st.out 2>&1; echo "exit $? seconds $(( $(date +%s) - T0 ))" >> $W/$st.out )
  tail -1 $W/$st.out
  trash $W/scratch_$st
done
