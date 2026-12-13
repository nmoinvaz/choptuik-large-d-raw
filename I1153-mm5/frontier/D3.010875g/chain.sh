#!/bin/bash
# the pilot with --jac f64g, the branch check, then the replan with --jac f64g if it passes
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274/I1153-mm5/frontier; F=$R/D3.010875g
Z=$R/D3.0109375c/nh3109375cf_D3.010937_M320.npz
D0=2.0783657248774486745200736926125732060933282014211
THREADS=10 NICE=10 bash $S/pj2.sh $F/run.log $Z $F --D 3.010875 --Delta0 $D0 --tag nh310875g --threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --jac f64g
J=$(ls $F/nh310875g_D3.0108*_M320.json); NZ=${J%.json}.npz
ok=$($HOME/Source/venv-1274/bin/python -I $S/chk_rp.py "$J" "$D0" "$NZ" 2>&1)
echo "$(date -u '+%H:%M:%S') chain check: $ok" >> $F/probe_stop.txt
case "$ok" in
  yes*) NICE=10 bash $S/pj2.sh $F/run_rp.out $NZ $F --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh310875gr --tol 1e-26 --floor_cut 10 --threads 10 --jac f64g ;;
  *) echo "$(date -u '+%H:%M:%S') chain: stop, the replan did not start ($ok)" >> $F/probe_stop.txt ;;
esac
