#!/bin/bash
# t5's 20:28 order: lane B's D 3.01090625 state after call 1, no max-norm cut, the gate at 3 calls; the branch check, then the replan if it passes
S=$HOME/Source/i1274-scratch; F=$HOME/Source/raw-1274/I1153-mm5/frontier/D3.01090625cg
ST=$HOME/Source/raw-1274/I1153-mm5/frontier/D3.01090625c/nh31090625c_D3.010906_M320_fail.npz
D0=2.0788500876252843102322968155831369690311748051067
echo "$(date -u '+%H:%M:%S') launch cg, 8 threads" >> $F/probe_stop.txt
NICE=10 bash $S/pj2.sh $F/run.log $ST $F --tag nh31090625cg --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8
J=$F/nh31090625cg_D3.010906_M320.json; NZ=$F/nh31090625cg_D3.010906_M320.npz
ok=$($HOME/Source/venv-1274/bin/python -I $S/chk_rp.py "$J" "$D0" "$NZ" 2>&1)
echo "$(date -u '+%H:%M:%S') chain check: $ok" >> $F/probe_stop.txt
case "$ok" in
  yes*) NICE=10 bash $S/pj2.sh $F/run_rp.out $NZ $F --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh31090625cgr --tol 1e-26 --floor_cut 10 --threads 8 ;;
  *) echo "$(date -u '+%H:%M:%S') chain: stop, the replan did not start ($ok)" >> $F/probe_stop.txt ;;
esac
