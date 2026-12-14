#!/bin/bash
# t5's 01:17 order: the nleq damping, after the fblocks chain, 8 threads: control, planted truth, q's copy step
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274/I1153-mm5/frontier; F=$R/nleq
Z=$R/D3.01090625cg/nh31090625cgr_D3.010906_M320.npz
PY=$HOME/Source/venv-1274/bin/python
DC=2.0788502472576936552546305980671239880175464839407   # cg's converged Delta
DP=2.0788602472576936552546305980671239880175464839407   # plus 1e-5
D0=2.0786082394041329322782584732424669790307063468962   # q's copy start
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
until grep -q "chain fblocks rc" $R/fblocks/chain.out 2>/dev/null; do sleep 20; done
# t5, 01:27: the qg continuation of q (D3.010890625qg, and its replan at a pass) runs first
until grep -q "chain qg rc" $R/D3.010890625qg/chain.out 2>/dev/null; do sleep 20; done
while pgrep -f "tag nh310890625q" > /dev/null; do sleep 20; done
log "fblocks chain ended, no q pilot: starting the control"
mkdir -p $F/ctl $F/p1 $F/real
NICE=10 bash $S/pjn.sh $F/run_ctl.out $Z $F/ctl --Delta0 $DP --damping nleq --nleq_mutate sign --tag nl_ctl --threads 8 --tol 1e-26 --it_max 1
if grep -q "no lam passes the monotonicity test" $F/run_ctl.out && ! grep -q "Newton call 2" $F/run_ctl.out; then
  log "control: failed at call 1 as it must ($(grep -c 'nleq: lam' $F/run_ctl.out) trial lines)"
else
  log "STOP: the control did not fail at call 1 with the monotonicity message; runs 2 and 3 not started"; exit 0
fi
NICE=10 bash $S/pjn.sh $F/run_p1.out $Z $F/p1 --Delta0 $DP --damping nleq --tag nl_p1 --threads 8 --tol 1e-26 --it_max 6
J=$(ls $F/p1/nl_p1_D3.01*_M320.json 2>/dev/null | head -n 1)
v=$($PY -I - "$J" "$DC" <<'PY'
import json, sys
from decimal import Decimal
if not sys.argv[1]: print("no json"); sys.exit()
j = json.load(open(sys.argv[1]))
d = abs(Decimal(j["Delta_str"]) - Decimal(sys.argv[2]))
ok = j["converged"] is True and j["newton_calls"] <= 6 and d <= Decimal("1e-12")
print("pass" if ok else "FAIL", "converged", j["converged"], "calls", j["newton_calls"], "reason", j["reason"], "|Delta - answer|", d)
PY
)
log "planted truth: $v"
case "$v" in pass*) ;; *) log "STOP: the planted truth failed; run 3 not started"; exit 0 ;; esac
# t5, 01:20: run 3 waits for t5's word (the file GO_real); t5 may replace it with a step that removes the dominant part
log "planted truth passed: holding run 3 until $F/GO_real exists (t5's word)"
until [ -f $F/GO_real ]; do sleep 30; done
log "GO_real found: starting run 3"
NICE=10 bash $S/pjn.sh $F/run_real.out $Z $F/real --D 3.010890625 --Delta0 $D0 --damping nleq --tag nh310890625n --threads 8 --tol 1e-26 --it_max 10 --gate_calls 5 --gate_F 1e-3 --min_cut 0
J=$(ls $F/real/nh310890625n_D3.01*_M320.json 2>/dev/null | head -n 1); NZ=${J%.json}.npz
ok=$($PY -I $S/chk_rp.py "$J" "$D0" "$NZ" 2>&1)
log "real run check: $ok"
case "$ok" in
  yes*) NICE=10 bash $S/pjn.sh $F/run_rp.out $NZ $F/real --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh310890625nr --tol 1e-26 --floor_cut 10 --threads 8 ;;
  *) log "real run: no replan ($ok)" ;;
esac
log "nleq chain done"
