#!/bin/bash
# the pilot on the held start (dh610's pilot_point_main.sh settings with t5's 17:17 stops), the branch check, then the replan if it passes
S=$HOME/Source/i1274-scratch; F=$HOME/Source/raw-1274/I1153-mm5/frontier/D3.010875p
D0=2.0783657248774486745200736926125732060933282014211
ST=$(ls $F/nh310875ps_D*_M320.npz); [ $(echo "$ST" | wc -l) = 1 ] || { echo "not one start: $ST" >> $F/probe_stop.txt; exit 3; }
NICE=10 bash $S/pj2.sh $F/run.log $ST $F --it_max 8 --tag nh310875p --threads 10 --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-26 --floor_cut 10
J=$F/nh310875p_D3.010875_M320.json; NZ=$F/nh310875p_D3.010875_M320.npz
ok=$($HOME/Source/venv-1274/bin/python -I $S/chk_rp.py "$J" "$D0" "$NZ")
echo "$(date -u '+%H:%M:%S') chainA check: $ok" >> $F/probe_stop.txt
case "$ok" in
  yes*) NICE=10 bash $S/pj2.sh $F/run_rp.out $NZ $F --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh310875pr --tol 1e-26 --floor_cut 10 --threads 10 ;;
  *) echo "$(date -u '+%H:%M:%S') chainA: stop, the replan did not start ($ok)" >> $F/probe_stop.txt ;;
esac
