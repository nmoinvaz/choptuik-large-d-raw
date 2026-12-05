#!/bin/bash
# ds.sh TREE LABEL K: start from TREE's stored planted_{checks,results}_kK files, replace all plant records and the plant checks by
# LABEL/pfull_kK's (a record keeps its stored 'seconds', a wall clock), then run plants-check, real, ring, calib, recomplete, project, combine,
# table in order on that one data dir, each with its own stored work dropped (converge is not rerun here; chainK.sh does it). K = 19 runs
# with --nodes scan41J1250. Output: k6/LABEL/dsK/{data,STAGE.out}
TREE=$1; LABEL=$2; K=$3
PY=~/Source/venv-1169/bin/python
W=~/Source/i1191-dh370-work/k6/$LABEL; D=$W/ds$K/data; PF=$W/pfull_k$K/data
trash() { mkdir -p ~/.local/share/Trash/files; [ -e "$1" ] && mv "$1" ~/.local/share/Trash/files/"$(basename "$1")".$$.$RANDOM; true; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
IA=$TREE/solver/inner_amp
EXTRA=
case $K in 19) SC="scan39J1000 scan39J1250 scan41J1250 scan41J1500"; RING=C18-; EXTRA="--nodes scan41J1250";; 20) SC="scan41J1250 scan41J1500"; RING=C19-;;
  21) SC="scan43J1250 scan43J1500"; RING=C20-;; 22) SC="scan45J1250 scan45J1500"; RING=C21-;; esac
trash $W/ds$K; mkdir -p $D
for s in $SC; do ln -s $IA/$s $D/$s; done
cp $IA/planted_results_k$K.jsonl $IA/planted_checks_k$K.json $D/
[ -f $IA/planted_noise_k$K.jsonl ] && cp $IA/planted_noise_k$K.jsonl $D/
$PY - $D $PF $K <<'PYEOF'
import json, sys
d, pf, K = sys.argv[1:4]
c = json.load(open(f"{d}/planted_checks_k{K}.json")); p = json.load(open(f"{pf}/planted_checks_k{K}.json"))
for k in [k for k in c if k.startswith(f"K{K} plant") and k != f"K{K} plants check"]:
    c.pop(k)
for k, v in p.items():
    if k.startswith(f"K{K} plant") and k != f"K{K} plants check":
        c[k] = v
json.dump(c, open(f"{d}/planted_checks_k{K}.json", "w"), indent=1)
recs = {}
order = []
for l in open(f"{d}/planted_results_k{K}.jsonl"):
    if l.strip():
        r = json.loads(l); recs[r["name"]] = r; order.append(r["name"])
n = 0
for l in open(f"{pf}/planted_results_k{K}.jsonl"):
    if not l.strip():
        continue
    r = json.loads(l); o = recs.get(r["name"])
    if o is None:
        order.append(r["name"])
    elif {k: v for k, v in o.items() if k != "seconds"} != {k: v for k, v in r.items() if k != "seconds"}:
        n += 1
    if o is not None:
        r["seconds"] = o["seconds"]
    recs[r["name"]] = r
open(f"{d}/planted_results_k{K}.jsonl", "w").write("".join(json.dumps(recs[x]) + "\n" for x in order))
print(f"replaced {n} records by the full-plants rerun")
PYEOF
for st in plants-check real ring calib recomplete project combine table; do
  $PY - $D $K $st $RING <<'PYEOF'
import json, sys
d, K, st, ring = sys.argv[1:5]
key = {"plants-check": "plants check", "real": "real", "ring": "ring test", "calib": "calib", "recomplete": "recomplete",
       "project": "project", "combine": "combine"}.get(st)
c = json.load(open(f"{d}/planted_checks_k{K}.json"))
if key:
    c.pop(f"K{K} {key}", None)
json.dump(c, open(f"{d}/planted_checks_k{K}.json", "w"), indent=1)
drop = {"real": lambda n: n.startswith("N0 "), "ring": lambda n: n.startswith(ring)}.get(st, lambda n: False)
p = f"{d}/planted_results_k{K}.jsonl"
lines = [l for l in open(p) if l.strip()]
keep = [l for l in lines if not drop(json.loads(l)["name"])]
open(p, "w").writelines(keep)
print(f"{st}: dropped {len(lines) - len(keep)} records, key {key}")
PYEOF
  T0=$(date +%s)
  ( cd $IA && nice -n 10 $PY planted_k$K.py $st $EXTRA --data $D --scratch $W/ds$K/scratch_$st > $W/ds$K/$st.out 2>&1; echo "exit $? seconds $(( $(date +%s) - T0 ))" >> $W/ds$K/$st.out )
  tail -1 $W/ds$K/$st.out
  trash $W/ds$K/scratch_$st
done
