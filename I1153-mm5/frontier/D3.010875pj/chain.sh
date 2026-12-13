#!/bin/bash
# the pilot on D3.010875p's start with --junk 8 (nothing else changed), then the branch check read for the report (no replan: a junk solve that converges is not a table row)
S=$HOME/Source/i1274-scratch; F=$HOME/Source/raw-1274/I1153-mm5/frontier/D3.010875pj
ST=$HOME/Source/raw-1274/I1153-mm5/frontier/D3.010875p/nh310875ps_D3.010875_M320.npz
D0=2.0783657248774486745200736926125732060933282014211
NICE=10 bash $S/pj2.sh $F/run.log $ST $F --it_max 8 --tag nh310875pj --threads 10 --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-26 --floor_cut 10 --junk 8
ok=$($HOME/Source/venv-1274/bin/python -I $S/chk_rp.py $F/nh310875pj_D3.010875_M320.json "$D0" $F/nh310875pj_D3.010875_M320.npz 2>&1)
echo "$(date -u '+%H:%M:%S') chain check (read only, no replan): $ok" >> $F/probe_stop.txt
