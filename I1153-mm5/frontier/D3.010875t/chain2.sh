#!/bin/bash
# step 2 of t5's 18:28 order: the pilot from the tangent start, the branch check, then the replan if it passes
S=$HOME/Source/i1274-scratch; F=$HOME/Source/raw-1274/I1153-mm5/frontier/D3.010875t
ST=$HOME/Source/raw-1274/I1153-mm5/frontier/tangent/tan3109375_D3.010875_M320.npz
D0=2.0783657248774486745200736926125732060933282014211
[ -f "$ST" ] || { echo "$(date -u '+%H:%M:%S') no tangent start $ST" >> $F/probe_stop.txt; exit 3; }
NICE=10 bash $S/pj2.sh $F/run.log $ST $F --tag nh310875t --threads 10 --tol 1e-26 --min_cut 2 --it_max 8
J=$F/nh310875t_D3.010875_M320.json; NZ=$F/nh310875t_D3.010875_M320.npz
ok=$($HOME/Source/venv-1274/bin/python -I $S/chk_rp.py "$J" "$D0" "$NZ" 2>&1)
echo "$(date -u '+%H:%M:%S') chain2 check: $ok" >> $F/probe_stop.txt
case "$ok" in
  yes*) NICE=10 bash $S/pj2.sh $F/run_rp.out $NZ $F --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh310875tr --tol 1e-26 --floor_cut 10 --threads 10 ;;
  *) echo "$(date -u '+%H:%M:%S') chain2: stop, the replan did not start ($ok)" >> $F/probe_stop.txt ;;
esac
