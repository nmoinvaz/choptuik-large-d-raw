#!/bin/bash
# planted_k19.py real --nodes scan41J1250 on the item-2 fix, each in its own data copy:
#   plain    the stored records (nothing recomputed)
#   audit    the 3 N0 scan41J1250 records removed, so the stage recomputes them here (the audit's stage "real")
#   real     --mutate=real, which must fire
#   stored   --mutate=stored, which must fire
W=$HOME/Source/choptuik-1191/solver/inner_amp
O=$HOME/Source/i1191-dh370-work/k19
PY=$HOME/Source/venv-1169/bin/python
for m in plain audit real stored; do
  d=$O/$m; mkdir -p $d/data $d/scratch
  for f in planted_checks_k19.json planted_noise_k19.jsonl planted_results_k19.jsonl; do cp -p $W/$f $d/data/; done
  for s in scan39J1000 scan39J1250 scan41J1250 scan41J1500; do cp -rp $W/$s $d/data/; done
  if [ $m = audit ]; then
    python3 - $d/data/planted_results_k19.jsonl <<'PY'
import json, sys
p = sys.argv[1]
rows = [l for l in open(p) if l.strip()]
keep = [l for l in rows if not json.loads(l)["name"].startswith("N0 scan41J1250")]
print(f"dropped {len(rows) - len(keep)} of {len(rows)} records")
open(p, "w").writelines(keep)
PY
  fi
  arg=; case $m in real|stored) arg=--mutate=$m;; esac
  t0=$(date +%s)
  (cd $W && nice -n 10 $PY planted_k19.py real --nodes scan41J1250 --data $d/data --scratch $d/scratch $arg > $d/real.out 2>&1; echo "exit $? seconds $(( $(date +%s) - t0 ))" >> $d/real.out)
done
echo done > $O/run_real.done
