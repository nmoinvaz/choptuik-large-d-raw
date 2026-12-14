#!/bin/bash
# t5's 02:02 order: a 22nd node at x 0.9875 for the horizon series; C (D 3.016) as the null test, then F (D 3.01090625)
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274; H=$R/I1153-mm5/frontier/h22
PY=$HOME/Source/venv-1274/bin/python
CS=$R/I1153-dh610/nh/nh_D3.0160_M320.npz
FS=$R/I1153-mm5/frontier/D3.01090625cg/nh31090625cgr_D3.010906_M320.npz
DC=2.1522138118427589401711647786727944500936712308618   # the 21-node row at D 3.016
DF=2.0788502472576936552546305980671239880175464839407   # cgr, the 21-node row at D 3.01090625
log() { echo "$(date -u '+%H:%M:%S') $*" >> $H/probe_stop.txt; }
chk() {  # chk JSONGLOB DELTA21 : prints "pass|FAIL converged .. calls .. reason .. dDelta .."
  J=$(ls $1 2>/dev/null | head -n 1)
  $PY -I - "$J" "$2" <<'PY'
import json, sys
from decimal import Decimal
if not sys.argv[1]: print("FAIL no json"); sys.exit()
j = json.load(open(sys.argv[1]))
d = Decimal(j["Delta_str"]) - Decimal(sys.argv[2])
print("pass" if j["converged"] is True and abs(d) <= Decimal("1e-14") else "FAIL", "converged", j["converged"], "calls", j["newton_calls"], "reason", j["reason"], "F", j["F"], "Delta22-Delta21", d)
PY
}
until grep -q "chain fblocks rc" $R/I1153-mm5/frontier/fblocks/chain.out 2>/dev/null; do sleep 10; done
while pgrep -f "i1153/fblocks.py" > /dev/null; do sleep 10; done
log "C: node_half on $(basename $CS)"
NICE=10 bash $S/nho.sh $H/run_C_nh.out $CS $H/C/start_D3.016.npz --side horizon --threads 8; rc=$?
log "C node_half exit $rc: $(grep -E '^(N1|N2|N3|block between|PASS|FAIL)' $H/run_C_nh.out | tr '\n' '|' | cut -c1-600)"
[ $rc -eq 0 ] || { log "STOP: C node_half failed, nothing else started"; exit 0; }
NICE=10 bash $S/pjo.sh $H/run_C.out $H/C/start_D3.016.npz $H/C --tag nh3160h22 --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 6
v=$(chk "$H/C/nh3160h22_D3.01*_M320.json" $DC)
log "C check: $v"
case "$v" in pass*) ;; *) log "STOP: C did not pass, F not started"; exit 0 ;; esac
log "F: node_half on $(basename $FS)"
NICE=10 bash $S/nho.sh $H/run_F_nh.out $FS $H/F/start_D3.01090625.npz --side horizon --threads 8; rc=$?
log "F node_half exit $rc: $(grep -E '^(N1|N2|N3|block between|PASS|FAIL)' $H/run_F_nh.out | tr '\n' '|' | cut -c1-600)"
[ $rc -eq 0 ] || { log "STOP: F node_half failed, F pilot not started"; exit 0; }
NICE=10 bash $S/pjo.sh $H/run_F.out $H/F/start_D3.01090625.npz $H/F --tag nh31090625h22 --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8
v=$(chk "$H/F/nh31090625h22_D3.01*_M320.json" $DF)
log "F check: $v"
log "h22 chain done"
