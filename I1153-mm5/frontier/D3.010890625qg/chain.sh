#!/bin/bash
# t5's 01:27 order: q continued from its gate-stopped state, as cg was; the Delta bar and the replan at a pass; starts when the fblocks chain ends
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274/I1153-mm5/frontier; F=$R/D3.010890625qg
ST=$R/D3.010890625q/nh310890625q_D3.010891_M320_fail.npz
D0=2.0786082394041329322782584732424669790307063468962
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
[ -f "$ST" ] || { log "chain: no start state $ST"; exit 1; }
until grep -q "chain fblocks rc" $R/fblocks/chain.out 2>/dev/null; do sleep 20; done
while pgrep -f "i1153/fblocks.py" > /dev/null; do sleep 10; done
log "fblocks chain ended: launch qg, 8 threads"
NICE=10 bash $S/pj2.sh $F/run.log $ST $F --tag nh310890625qg --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8
J=$(ls $F/nh310890625qg_D3.01*_M320.json 2>/dev/null | head -n 1); NZ=${J%.json}.npz
ok=$($HOME/Source/venv-1274/bin/python -I $S/chk_rp.py "$J" "$D0" "$NZ" 2>&1)
log "chain check: $ok"
case "$ok" in
  yes*) log "chain: converged within the bar, replan starts"
        NICE=10 bash $S/pj2.sh $F/run_rp.out $NZ $F --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh310890625qgr --tol 1e-26 --floor_cut 10 --threads 8 ;;
  "no True"*) log "chain: converged OFF the bar (a different solution at this D): no replan, state kept ($ok)" ;;
  *) log "chain: stop, not converged: no replan ($ok)" ;;
esac
log "qg chain done"
