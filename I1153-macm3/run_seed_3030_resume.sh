#!/bin/bash
# #1153 M 384 on macm3, t5's hc 2026-12-06 00:3x UTC, option (A): resume the seed solve of D 3.030 from its checkpoint (state 1)
# with --min_cut 1.2, one call per pilot.py invocation (--it_max N resumes and runs call N), so that after every call this
# script applies the branch guard (|Delta - 2.3132677466802840| > 1e-6: stop and report, dh610's M 320 value) and the
# two-small-lam stop (the last two lam <= 0.125; pilot.py keeps no lam history across invocations). The stall, floor and
# gate rules are pilot.py's. Converged: one replan. Stop reasons go to seed3030b_stopped.txt and the exit word to seed3030b.exit.
set -uo pipefail
RAW=$HOME/Source/choptuik-large-d-raw-i1153
F=$RAW/I1153-macm3
OUT=$F/m384
REFD=2.3132677466802840
JL=$OUT/q384s_D3.0300_M384.jsonl
JS=$OUT/q384s_D3.0300_M384.json
source $HOME/Source/venv-macm3-i1153/bin/activate
cd $HOME/Source/choptuik-i1153m3/hp
stop() { echo "$(date -u '+%H:%M:%S UTC') STOP: $1" >> $F/seed3030b_stopped.txt; echo "stop" > $F/seed3030b.exit; exit 0; }
for N in 2 3 4 5 6 7 8 9 10 11 12; do
  caffeinate -is nice -n 10 python3 i1153/pilot.py $OUT/seed384_from320_D3.0300.npz $OUT --D 3.030 --it_max $N --tag q384s \
    --threads 8 --start_max 0.4 --min_cut 1.2 --gate_calls 3 --gate_F 1e-3 --A 2.5e-3 >> $F/chain_m384.log 2>&1
  rc=$?
  nl=$(wc -l < $JL)
  [ "$nl" -eq $((N + 1)) ] || stop "after call $N (pilot rc $rc) the jsonl has $nl lines, expected $((N + 1))"
  reason=$(jq -r .reason $JS); conv=$(jq -r .converged $JS)
  g=$(python3 -c "
import json
L=[json.loads(l) for l in open('$JL')]
d=float(L[-1]['Delta_str'][:25])-$REFD
lams=[r.get('lam') for r in L[1:]]
print('%.3e %s' % (d, 'guard' if abs(d)>1e-6 else ('smalllam' if len(lams)>=2 and max(lams[-2:])<=0.125 else 'ok')))
")
  echo "$(date -u '+%H:%M:%S UTC') call $N: reason $reason, converged $conv, Delta - dh610's M 320 value, then verdict: $g" >> $F/seed3030b.log
  case "$g" in *guard) stop "branch guard after call $N: Delta - $REFD = ${g%% *}" ;; esac
  if [ "$conv" = "true" ]; then
    caffeinate -is nice -n 10 python3 i1153/pilot.py $OUT/q384s_D3.0300_M384.npz $OUT --replan --tag q384sr --threads 8 \
      --A 2.5e-3 >> $F/chain_m384.log 2>&1
    echo $? > $F/seed3030r2.exit; echo "converged" > $F/seed3030b.exit; exit 0
  fi
  [ "$reason" = "it_max" ] || stop "pilot.py reason $reason after call $N"
  case "$g" in *smalllam) stop "the last two lam <= 0.125 after call $N" ;; esac
done
stop "12 calls reached"
