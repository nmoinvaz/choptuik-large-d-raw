#!/bin/bash
# t5's 07:16 order: when the walk to D 3.010875 passes its bar, walk to D 3.01084375 from its state, the same way
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274; H=$R/I1153-mm5/frontier/h22
PY=$HOME/Source/venv-1274/bin/python; T="$PY -I $H/h22_tools.py"
log() { echo "$(date -u '+%H:%M:%S') $*" >> $H/probe_stop.txt; }
until grep -q "queue 2 chain done" $H/probe_stop.txt 2>/dev/null; do
  if ! kill -0 28728 2>/dev/null && ! grep -q "queue 2 chain done" $H/probe_stop.txt; then
    log "chain3: chain2 ended without its done line, nothing started"; exit 0; fi
  sleep 30
done
v=$(grep -E "walk check: (yes|no) " $H/probe_stop.txt | tail -n 1)
case "$v" in
  *"walk check: yes "*) log "chain3: W1 verdict yes ($v), starting W2" ;;
  *) log "chain3: STOP, W1 verdict is not yes ($v); W2 not started"; exit 0 ;;
esac
WJ=$(ls $H/W/nh3108750h22w_D*_M320.json | head -n 1); WN=${WJ%.json}.npz
FJ=$H/F/nh31090625h22_D3.010906_M320.json; J1=$(ls $H/R1/nh3109375h22_D*_M320.jsonl | head -n 1)
D0=$($T lagr_json 3.01084375 3.010875 $WJ 3.01090625 $FJ 3.0109375 $J1)
D0b=$($PY -I - "$WJ" "$FJ" "$J1" <<'PYEOF'
import json, sys
from decimal import Decimal, getcontext
getcontext().prec = 60
w = Decimal(json.load(open(sys.argv[1]))["Delta_str"]); f = Decimal(json.load(open(sys.argv[2]))["Delta_str"])
r = Decimal([json.loads(l) for l in open(sys.argv[3]) if l.strip()][-1]["Delta_str"])
print(3 * w - 3 * f + r)
PYEOF
)
$PY -I -c "import sys; from decimal import Decimal as D, getcontext; getcontext().prec=60; sys.exit(0 if abs(D(sys.argv[1])-D(sys.argv[2])) < D('1e-50') else 1)" "$D0" "$D0b" || { log "chain3: STOP, Delta0 by lagr_json $D0 differs from 3 D(W) - 3 D(F) + D(R1) $D0b"; exit 0; }
log "chain3: Delta0 $D0 (3 D(3.010875) - 3 D(F) + D(R1); both formulas equal)"
cat >> $H/README.md <<EOT

W2 Delta0 (written $(date -u '+%Y-%m-%d %H:%M') UTC, before W2 starts): $D0
From D(3.010875) $($PY -I -c "import json;print(json.load(open('$WJ'))['Delta_str'])"), D(F, 3.01090625) $($PY -I -c "import json;print(json.load(open('$FJ'))['Delta_str'])"), D(R1, 3.0109375, after call 2) $($PY -I -c "import json;print([json.loads(l) for l in open('$J1') if l.strip()][-1]['Delta_str'])"); Delta0 = 3 D(3.010875) - 3 D(F) + D(R1), in Decimal at 60 digits, checked by lagr_json.
EOT
mkdir -p $H/W2
NICE=10 bash $S/pjo.sh $H/run_W2.out $WN $H/W2 --D 3.01084375 --Delta0 $D0 --tag nh31084375h22w --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8
WJ2=$(ls $H/W2/nh31084375h22w_D*_M320.json 2>/dev/null | head -n 1)
ok=$($PY -I $S/chk_rp.py "$WJ2" "$D0" "${WJ2%.json}.npz" 2>&1)
log "W2 walk check: $ok"
log "chain3 done"
