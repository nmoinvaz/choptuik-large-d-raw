#!/bin/bash
# rii.sh: chart check, its control, the gate, then the main run on the call-2 state (D 3.03 M 320)
source ~/Source/venv-1274m/bin/activate
cd ~/Source/choptuik-1274m
F=~/Source/choptuik-large-d-raw/I1274-dh370/D3.03_M320_f/rii
ST=~/Source/i1274-dh370-work/states/p5yf_call2.npz
SG=7.01982603124736
for m in "" "--mutate=chart"; do
  n=check${m:+_control}
  date -u "+%F %T $n start"
  nice -n 10 python3 hp/i1274/rii.py $F/$n.jsonl $ST --sigma $SG --tilt --check_only --plan stored --threads 6 $m > $F/$n.log 2>&1
  echo "$n exit $?"
done
python3 - $F <<'PY' || { echo "gate: stop"; exit 3; }
import re, sys
f = sys.argv[1]
def val(n):
    return float(re.search(r"\|F\| (\S+)", open(f"{f}/{n}.log").read().split("plan")[-1]).group(1))
a, c = val("check"), val("check_control")
print(f"gate: check {a:.3e} control {c:.3e}")
ok = 7.74e-14 <= a <= 7.74e-12 and c > 1e-10
sys.exit(0 if ok else 1)
PY
date -u '+%F %T main start'
/usr/bin/time -v nice -n 10 timeout 48h python3 hp/i1274/rii.py $F/run.jsonl $ST --sigma $SG --tilt --storage block --plan stored --max_it 16 --tol 1e-15 --newton 1 --compare --save $F/p5yf_call2_newton.npz --threads 6 > $F/run.log 2>&1
echo "main exit $?"; date -u '+%F %T main end'
