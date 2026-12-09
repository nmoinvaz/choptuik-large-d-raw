#!/bin/bash
# #1153 D 3.020, t5's order 2026-12-09 01:36 UTC: one Newton call on the exact resample of mqf (rn/seed384_from320_D3.0200.npz) replanned to M 384's own plan (--replan, tag rn384r).
# Stop rules as before; no call starts if its predicted end (now + 5400 s) is after the budget end 2026-12-09 03:45 UTC. Files: rn384r_D3.0200_M384.*, rn384r_3020.{log,exit}.
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3
OUT=$F/rn
REFD=2.2033045297805868301
DEADLINE=1796787900
JL=$OUT/rn384r_D3.0200_M384.jsonl
JS=$OUT/rn384r_D3.0200_M384.json
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
[ $(( $(date -u +%s) + 5400 )) -le $DEADLINE ] || { echo "$(date -u '+%H:%M:%S UTC') STOP: not started, its predicted end is after 03:45 UTC" >> $F/rn384r_3020.log; echo stop > $F/rn384r_3020.exit; exit 0; }
caffeinate -is nice -n 10 python i1153/pilot.py $OUT/seed384_from320_D3.0200.npz $OUT --it_max 1 --tag rn384r --replan \
  --threads 8 --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-12 >> $F/rn384r_3020_pilot.log 2>&1
rc=$?
reason=$(jq -r .reason $JS 2>/dev/null); conv=$(jq -r .converged $JS 2>/dev/null)
python - >> $F/rn384r_3020.log <<PY
import json
L = [json.loads(l) for l in open("$JL")]
r = L[-1]
d = float(r["Delta_str"][:25]) - $REFD
print("$(date -u '+%H:%M:%S UTC') pilot rc $rc, reason $reason, converged $conv, rows %d, |F| %.3e, lam %s, dz %s, piv %s, steps %d, Delta - dh610's M 320 value %.3e" % (len(L), r["F"], r.get("lam"), r.get("dz"), r.get("piv"), r["steps"], d))
PY
echo done > $F/rn384r_3020.exit
