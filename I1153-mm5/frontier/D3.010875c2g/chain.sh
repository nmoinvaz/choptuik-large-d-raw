#!/bin/bash
# t5's 18:42 order: lane B's D 3.010875 state after call 1, no max-norm cut, the gate at 3 calls; the branch check, then the replan if it passes
S=$HOME/Source/i1274-scratch; F=$HOME/Source/raw-1274/I1153-mm5/frontier/D3.010875c2g
ST=$HOME/Source/raw-1274/I1153-mm5/frontier/D3.010875c2/nh310875c2_D3.010875_M320_fail.npz
D0=2.0783657248774486745200736926125732060933282014211
NICE=10 bash $S/pj2.sh $F/run.log $ST $F --tag nh310875c2g --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8
J=$F/nh310875c2g_D3.010875_M320.json; NZ=$F/nh310875c2g_D3.010875_M320.npz
ok=$($HOME/Source/venv-1274/bin/python -I $S/chk_rp.py "$J" "$D0" "$NZ" 2>&1)
echo "$(date -u '+%H:%M:%S') chain check: $ok" >> $F/probe_stop.txt
case "$ok" in
  yes*) NICE=10 bash $S/pj2.sh $F/run_rp.out $NZ $F --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh310875c2gr --tol 1e-26 --floor_cut 10 --threads 8 ;;
  *) echo "$(date -u '+%H:%M:%S') chain: stop, the replan did not start ($ok)" >> $F/probe_stop.txt ;;
esac
