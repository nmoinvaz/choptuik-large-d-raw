#!/bin/bash
# start check (--it_max 0, 2 threads), then the pilot if the start reads as t5's numbers (3.92e-02, 2366 steps, margin 5.697e-04)
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274/I1153-mm5/frontier; F=$R/D3.010875c2
Z=$R/D3.0109375c/nh3109375cf_D3.010937_M320.npz
D0=2.0783657248774486745200736926125732060933282014211
NICE=15 bash $S/pj2.sh $F/chk/chk.log $Z $F/chk --D 3.010875 --Delta0 $D0 --tag chk --threads 2 --it_max 0
if grep -q "state 0: |F| 3.92e-02" $F/chk/chk.log && grep -q "2366 tilted steps, margin 5.697e-04" $F/chk/chk.log; then
  echo "$(date -u '+%H:%M:%S') start check matches t5: launch" >> $F/probe_stop.txt
  bash $S/pj2.sh $F/run.log $Z $F --D 3.010875 --Delta0 $D0 --tag nh310875c2 --threads 8 --tol 1e-26 --min_cut 2 --it_max 8
else
  echo "$(date -u '+%H:%M:%S') start check does not match t5 (3.92e-02, 2366, 5.697e-04): stop" >> $F/probe_stop.txt
fi
