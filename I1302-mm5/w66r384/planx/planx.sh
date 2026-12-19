#!/bin/bash
# #1302: why mm5's and dh610's M' 384 solves at W66 differ in Delta by 5.2e-16. One-call |F| (--it_max 0) of each
# converged state under its own and the other's plan (segs) and chart (h, h'), on mm5.
set -u
O=/Users/nathan/Source/raw-1302m/I1302-mm5/w66r384/planx
PY=/Users/nathan/Source/venv-prab-M/bin/python
R=/Users/nathan/Source/choptuik-large-d-raw
cd /Users/nathan/Source/t5-1302m/hp
git -C $R fetch -q origin
git -C $R show origin/main:I1302-dh610/stage3/seed/a384w66_D3.008844_M384.npz > $O/a384.npz
cp -p ../../raw-1302m/I1302-mm5/w66r384/r384w66_D3.008844_M384.npz $O/r384.npz
$PY - "$O" <<'PYEOF'
import sys, json, numpy as np
sys.path.insert(0, "python")
from hpkernel.driver import load, save
O = sys.argv[1]
ah, al, am = load(O + "/a384.npz")
rh, rl, rm = load(O + "/r384.npz")
save(O + "/x_both.npz", rh, rl, dict(rm, segs=am["segs"], h=am["h"], hp=am["hp"], map_planned=True))
save(O + "/x_plan.npz", rh, rl, dict(rm, segs=am["segs"], map_planned=True))
save(O + "/x_chart.npz", rh, rl, dict(rm, h=am["h"], hp=am["hp"]))
print("max|h diff|", max(abs(a - b) for a, b in zip(am["h"], rm["h"])), "max|hp diff|", max(abs(a - b) for a, b in zip(am["hp"], rm["hp"])))
PYEOF
for c in a384 r384 x_plan x_chart x_both; do
  nice -n 10 $PY i1153/pilot.py $O/$c.npz $O --threads 4 --it_max 0 --tag px_$c > $O/$c.out 2>&1
  echo "$c rc $? $(grep -o 'state 0: |F| [0-9.e+-]*' $O/$c.out | head -1) $(grep -o 'tilted steps [^,]*\|[0-9]* tilted steps' $O/$c.out | head -1)"
done
echo done
