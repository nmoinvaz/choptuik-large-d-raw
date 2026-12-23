#!/bin/bash
# one L0: seg, paths, bridge, peaks, inputs, close at ln n = L0 (u* 0.0045, 0.0072, 0.00855; pad 1e-12 and 5e-8)
L=$1
cd ~/w364x/solver/proof
R=~/raw364x/I364-j1close3-sprite/scan/L$L
mkdir -p $R
PY=~/venv/bin/python
for u in 0.0045 0.0072 0.00855; do (ulimit -v 4500000; nice -n 10 $PY j1_close_M3.py seg --L0=$L --u=$u --out=$R/seg_$u.json > $R/seg_$u.log 2>&1); done
T1=0.0030,0.0034,0.0038,0.0042,0.0050
T2=0.0033,0.0036,0.0040,0.0045,0.0052
T3=0.0048,0.0055,0.0058,0.0060,0.0062
i=1
for T in $T1 $T2 $T3; do
  (ulimit -v 4500000; nice -n 10 $PY j1_h2_path_M3.py path --M=3 --L0=$L --targets=$T --json=$R/path_$i.json > $R/path_$i.log 2>&1) &
  i=$((i+1))
done
wait
(ulimit -v 4500000; nice -n 10 $PY j1_close_M3.py h2 --L0=$L --lnn=$L --pad=1e-12,5e-8 --path=$R/path_1.json,$R/path_2.json,$R/path_3.json --out=$R/bridge.json > $R/bridge.log 2>&1)
$PY - <<PYEOF
import json
d=json.load(open("$R/bridge.json"))
ts=sorted({t for r in d["rows"] if r["closes"] for t in r["targets"]})
print(",".join(str(t) for t in ts))
open("$R/targets.txt","w").write(",".join(str(t) for t in ts))
PYEOF
TG=$(cat $R/targets.txt)
if [ -n "$TG" ]; then
  (ulimit -v 4500000; nice -n 10 $PY j1_close_M3.py peak --L0=$L --targets=$TG --out=$R/peak.json > $R/peak.log 2>&1)
fi
(ulimit -v 4500000; nice -n 10 $PY j1_close_M3.py inputs --L0=$L --lnn=$L --h2=$R/bridge.json --out=$R/inputs.json > $R/inputs.log 2>&1)
