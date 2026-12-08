#!/bin/bash
# #1153 M 384 on macm3, t5's hc 2026-12-08 ~19:5x UTC, option (b): the M 384 solve at D 3.028 on the re-noded chart from the resampled
# seed (rn/seed384_from320_D3.0280.npz, desk/build_seed_rn.py). One call per pilot.py invocation (--it_max N resumes the checkpoint and runs call N),
# so that after every call this script applies the branch guard (|Delta - 2.2929411656406281688| > 1e-6: stop and report, dh610's M 320
# value) and the two-small-lam stop (the last two lam <= 0.125; pilot.py keeps no lam history across invocations). pilot.py's own
# rules: floor, cut (--min_cut 2), floor_cut (default 10), stall, gate. Feeder tolerance 1e-12 (reason tol), no replan.
# Stop reasons go to rn384_stopped.txt, the log line per call to rn384.log, the exit word to rn384.exit.
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3
OUT=$F/rn
REFD=2.2929411656406281688
JL=$OUT/rn384_D3.0280_M384.jsonl
JS=$OUT/rn384_D3.0280_M384.json
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
stop() { echo "$(date -u '+%H:%M:%S UTC') STOP: $1" >> $F/rn384_stopped.txt; echo "stop" > $F/rn384.exit; exit 0; }
for N in 1 2 3 4 5 6 7 8; do
  caffeinate -is nice -n 10 python i1153/pilot.py $OUT/seed384_from320_D3.0280.npz $OUT --it_max $N --tag rn384 \
    --threads 8 --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-12 >> $F/rn384_pilot.log 2>&1
  rc=$?
  nl=$(wc -l < $JL)
  [ "$nl" -eq $((N + 1)) ] || stop "after call $N (pilot rc $rc) the jsonl has $nl lines, expected $((N + 1))"
  reason=$(jq -r .reason $JS); conv=$(jq -r .converged $JS)
  g=$(python -c "
import json
L=[json.loads(l) for l in open('$JL')]
d=float(L[-1]['Delta_str'][:25])-$REFD
lams=[r.get('lam') for r in L[1:]]
print('%.3e %s' % (d, 'guard' if abs(d)>1e-6 else ('smalllam' if len(lams)>=2 and max(lams[-2:])<=0.125 else 'ok')))
")
  echo "$(date -u '+%H:%M:%S UTC') call $N: reason $reason, converged $conv, Delta - dh610's M 320 value, then verdict: $g" >> $F/rn384.log
  case "$g" in *guard) stop "branch guard after call $N: Delta - $REFD = ${g%% *}" ;; esac
  if [ "$conv" = "true" ]; then echo "converged" > $F/rn384.exit; exit 0; fi
  [ "$reason" = "it_max" ] || stop "pilot.py reason $reason after call $N"
  case "$g" in *smalllam) stop "the last two lam <= 0.125 after call $N" ;; esac
done
stop "8 calls reached"
