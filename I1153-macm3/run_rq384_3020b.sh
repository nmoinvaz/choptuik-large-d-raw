#!/bin/bash
# #1153 D 3.020 at M 384 from the march start (build rq384s: 3.022/3.024/3.026 parabola, h and plan rebuilt at 3.020, 2230 steps).
# t5's rules: calls 1 and 2; calls 3 and 4 only if call 1 cuts |F| by 3x or more and call 2 by 10x or more (t5, 2026-12-09 ~04:56) and the smallest pivot stays above 1e-6;
# a smallest pivot below 1e-6 (the 1e-8 level) stops at once; floor rule (min_cut 2, two lam <= 0.125, gate 3 calls/1e-3) kept.
# Guard on Delta: 1e-5 from the M 320 value (the series start differs from it by 4.0e-6). Files rq384_D3.0200_M384.*, rq384_3020.{log,exit}, stopped file rq384_3020_stopped.txt.
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3
O=$F/stepq384
REFD=2.2033045297805868301
JL=$O/rq384_D3.0200_M384.jsonl
JS=$O/rq384_D3.0200_M384.json
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
stop() { echo "$(date -u '+%H:%M:%S UTC') STOP: $1" >> $F/rq384_3020_stopped.txt; echo stop > $F/rq384_3020.exit; exit 0; }
while pgrep -f "pilot.py .*rq384s_D3.0200" > /dev/null; do sleep 20; done
for N in 1 2 3 4; do
  [ "$(wc -l < $JL 2>/dev/null || echo 0)" -ge $((N + 1)) ] || [ "$(jq -r .converged $JS 2>/dev/null)" = "true" ] || [ "$(jq -r .reason $JS 2>/dev/null)" != "it_max" -a -f $JS -a $N -gt 1 ] || caffeinate -is nice -n 10 python i1153/pilot.py $O/rq384s_D3.0200_M384.npz $O --it_max $N --tag rq384 --threads 8 \
    --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-12 >> $F/rq384_3020_pilot.log 2>&1
  rc=$?
  reason=$(jq -r .reason $JS 2>/dev/null); conv=$(jq -r .converged $JS 2>/dev/null)
  v=$(python3 - <<PY
import json
L = [json.loads(l) for l in open("$JL")]
r = L[-1]
d = float(r["Delta_str"][:25]) - $REFD
F = [x["F"] for x in L]
cuts = [F[i] / F[i + 1] for i in range(len(F) - 1)]
pivs = [x["piv"][0] for x in L[1:] if x.get("piv")]
lams = [x.get("lam") for x in L[1:]]
ok_piv = all(p >= 1e-6 for p in pivs)
ok_cut = len(cuts) >= 2 and cuts[0] >= 3 and cuts[1] >= 10
print("rows %d F %.3e cuts %s pivmin %s lam %s Delta-REFD %.3e %s %s %s" % (len(L), F[-1], ["%.3g" % c for c in cuts], ["%.4g" % p for p in pivs], lams, d,
      "pivok" if ok_piv else "pivlow", "cutok" if ok_cut else "cutlow", "guard" if abs(d) > 1e-5 else ("smalllam" if len(lams) >= 2 and max(lams[-2:]) <= 0.125 else "ok")))
PY
)
  echo "$(date -u '+%H:%M:%S UTC') call $N: pilot rc $rc, reason $reason, converged $conv, $v" >> $F/rq384_3020.log
  if [ "$conv" = "true" ]; then echo converged > $F/rq384_3020.exit; exit 0; fi
  case "$v" in *pivlow*) stop "smallest pivot below 1e-6 after call $N" ;; esac
  case "$v" in *guard) stop "Delta guard after call $N" ;; esac
  [ "$reason" = "it_max" ] || stop "pilot.py reason $reason after call $N"
  case "$v" in *smalllam) stop "the last two lam <= 0.125 after call $N" ;; esac
  if [ "$N" = 2 ]; then case "$v" in *cutlow*) stop "after call 2 call 1 cut under 3 or call 2 under 10: no calls 3 and 4 (t5's rule)" ;; esac; fi
done
stop "4 calls reached"
