#!/bin/bash
# #1153 M 384 on macm3, t5's hc 2026-12-09 ~00:35 UTC: the same test as at 3.028 at D 3.020, re-noded chart, seed rn/seed384_from320_D3.0200.npz (desk/resample_rn3020.md).
# As run_rn384.sh, with three changes: the branch guard is |Delta - 2.2499424415683923887| > 1e-6 (dh610's M 320 value), a converged json ends the loop before the
# jsonl line count is checked (a state that meets tol writes no line), and no call starts when its predicted end (now + 4100 s) is after the budget end 2026-12-09 01:36 UTC.
# Stop reasons go to rn384_3020_stopped.txt, the log line per call to rn384_3020.log, the exit word to rn384_3020.exit.
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3
OUT=$F/rn
REFD=2.2033045297805868301
DEADLINE=1796787900
JL=$OUT/rn384_D3.0200_M384.jsonl
JS=$OUT/rn384_D3.0200_M384.json
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
stop() { echo "$(date -u '+%H:%M:%S UTC') STOP: $1" >> $F/rn384_3020_stopped.txt; echo "stop" > $F/rn384_3020.exit; exit 0; }
for N in 1 2 3 4 5 6; do
  [ $(( $(date -u +%s) + 4100 )) -le $DEADLINE ] || stop "call $N not started: its predicted end is after the budget end 03:45 UTC 9 Dec"
  caffeinate -is nice -n 10 python i1153/pilot.py $OUT/seed384_from320_D3.0200.npz $OUT --it_max $N --tag rn384 \
    --threads 8 --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-12 >> $F/rn384_3020_pilot.log 2>&1
  rc=$?
  reason=$(jq -r .reason $JS); conv=$(jq -r .converged $JS)
  if [ "$conv" = "true" ]; then echo "$(date -u '+%H:%M:%S UTC') call $N: converged, reason $reason" >> $F/rn384_3020.log; echo "converged" > $F/rn384_3020.exit; exit 0; fi
  nl=$(wc -l < $JL)
  [ "$nl" -eq $((N + 1)) ] || stop "after call $N (pilot rc $rc) the jsonl has $nl lines, expected $((N + 1))"
  g=$(python -c "
import json
L=[json.loads(l) for l in open('$JL')]
d=float(L[-1]['Delta_str'][:25])-$REFD
lams=[r.get('lam') for r in L[1:]]
print('%.3e %s' % (d, 'guard' if abs(d)>1e-6 else ('smalllam' if len(lams)>=2 and max(lams[-2:])<=0.125 else 'ok')))
")
  echo "$(date -u '+%H:%M:%S UTC') call $N: reason $reason, converged $conv, Delta - dh610's M 320 value, then verdict: $g" >> $F/rn384_3020.log
  case "$g" in *guard) stop "branch guard after call $N: Delta - $REFD = ${g%% *}" ;; esac
  [ "$reason" = "it_max" ] || stop "pilot.py reason $reason after call $N"
  case "$g" in *smalllam) stop "the last two lam <= 0.125 after call $N" ;; esac
done
stop "6 calls reached"
