#!/bin/bash
# one L0 with several pads: seg, paths (kept if present), bridges, peaks, inputs, close
L=$1
PADS=1e-12,1e-10,1e-9,1e-8
cd ~/w364x/solver/proof
R=~/raw364x/I364-j1close3-sprite/scan/L$L
mkdir -p $R
PY=~/venv/bin/python
for u in 0.0045 0.0072 0.00855; do [ -s $R/seg_$u.json ] || (ulimit -v 4500000; nice -n 10 $PY j1_close_M3.py seg --L0=$L --u=$u --out=$R/seg_$u.json > $R/seg_$u.log 2>&1); done
T1=0.0030,0.0034,0.0038,0.0042,0.0050
T2=0.0033,0.0036,0.0040,0.0045,0.0052
T3=0.0048,0.0055,0.0058,0.0060,0.0062
i=1
for T in $T1 $T2 $T3; do
  if [ ! -s $R/path_$i.json ]; then
    (ulimit -v 4500000; nice -n 10 $PY j1_h2_path_M3.py path --M=3 --L0=$L --targets=$T --json=$R/path_$i.json > $R/path_$i.log 2>&1) &
  fi
  i=$((i+1))
done
wait
(ulimit -v 4500000; nice -n 10 $PY j1_close_M3.py h2 --L0=$L --lnn=$L --pad=$PADS --path=$R/path_1.json,$R/path_2.json,$R/path_3.json --out=$R/bridge2.json > $R/bridge2.log 2>&1)
TG=$($PY - <<PYEOF
import json
d=json.load(open("$R/bridge2.json"))
print(",".join(str(t) for t in sorted({t for r in d["rows"] if r["closes"] for t in r["targets"]})))
PYEOF
)
echo "targets $TG"
if [ -n "$TG" ]; then
  (ulimit -v 4500000; nice -n 10 $PY j1_close_M3.py peak --L0=$L --targets=$TG --out=$R/peak2.json > $R/peak2.log 2>&1)
fi
(ulimit -v 4500000; nice -n 10 $PY j1_close_M3.py inputs --L0=$L --lnn=$L --h2=$R/bridge2.json --out=$R/inputs.json > $R/inputs.log 2>&1)
for pad in 1e-12 1e-10 1e-9 1e-8; do
  $PY j1_close_M3.py close --L0=$L --lnn=$L --pad=$pad --seg=$R/seg_0.0045.json,$R/seg_0.0072.json,$R/seg_0.00855.json \
    --flows=$HOME/raw364x/I364-j1close3-sprite/flow/flow_0.0045.json,$HOME/raw364x/I364-j1close3-sprite/flow/flow_0.0072.json,$HOME/raw364x/I364-j1close3-sprite/flow/flow_0.00855.json --eps=$HOME/raw364x/I364-j1close3-sprite/flow/eps.json --inputs=$R/inputs.json \
    --h2=$R/bridge2.json --peak=$R/peak2.json --jarc=b8m3_lcj_arc_M3_L20.json --out=$R/close2_pad$pad.json > $R/close2_pad$pad.log 2>&1
  echo "L0 $L pad $pad exit $?"; tail -5 $R/close2_pad$pad.log | cut -c1-215
done
