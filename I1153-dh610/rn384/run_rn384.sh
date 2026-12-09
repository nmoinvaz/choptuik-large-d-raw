#!/bin/bash
# #1153 M 384 on dh610 (t5's hc 2026-12-09 ~01:15 UTC): macm3's run_rn384_3024.sh on dh610. Usage: run_rn384.sh D REFD DEADLINE_EPOCH PRED_S
# Stop reasons go to rn384_D<D>_stopped.txt, one log line per call to rn384_D<D>.log, the exit word to rn384_D<D>.exit.
set -uo pipefail
D=$1; REFD=$2; DEADLINE=$3; PRED=$4
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/rn384
JL=$O/rn384_D${D}_M384.jsonl
JS=$O/rn384_D${D}_M384.json
source $HOME/Source/venv-1153/bin/activate
export OPENBLAS_NUM_THREADS=1
cd $HOME/Source/choptuik-1153-renode/hp
stop() { echo "$(date -u '+%H:%M:%S UTC') STOP: $1" >> $O/rn384_D${D}_stopped.txt; echo "stop" > $O/rn384_D$D.exit; exit 0; }
for N in 1 2 3 4 5 6; do
  [ $(( $(date -u +%s) + PRED )) -le $DEADLINE ] || stop "call $N not started: its predicted end (now + $PRED s) is after the cap end"
  t0=$(date +%s)
  nice -n 10 python3 i1153/pilot.py $O/seed384_from320_D$D.npz $O --it_max $N --tag rn384 \
    --threads 6 --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-12 >> $O/rn384_D${D}_pilot.log 2>&1
  rc=$?
  PRED=$(( ($(date +%s) - t0) * 11 / 10 ))
  reason=$(jq -r .reason $JS); conv=$(jq -r .converged $JS)
  if [ "$conv" = "true" ]; then echo "$(date -u '+%H:%M:%S UTC') call $N: converged, reason $reason" >> $O/rn384_D$D.log; echo "converged" > $O/rn384_D$D.exit; exit 0; fi
  nl=$(wc -l < $JL)
  [ "$nl" -eq $((N + 1)) ] || stop "after call $N (pilot rc $rc) the jsonl has $nl lines, expected $((N + 1))"
  g=$(python3 -c "
import json
L=[json.loads(l) for l in open('$JL')]
d=float(L[-1]['Delta_str'][:25])-$REFD
lams=[r.get('lam') for r in L[1:]]
print('%.3e %s' % (d, 'guard' if abs(d)>1e-6 else ('smalllam' if len(lams)>=2 and max(lams[-2:])<=0.125 else 'ok')))
")
  echo "$(date -u '+%H:%M:%S UTC') call $N: reason $reason, converged $conv, Delta - M 320 value, then verdict: $g" >> $O/rn384_D$D.log
  case "$g" in *guard) stop "branch guard after call $N: Delta - $REFD = ${g%% *}" ;; esac
  [ "$reason" = "it_max" ] || stop "pilot.py reason $reason after call $N"
  case "$g" in *smalllam) stop "the last two lam <= 0.125 after call $N" ;; esac
done
stop "6 calls reached"
