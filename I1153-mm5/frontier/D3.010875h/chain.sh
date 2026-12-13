#!/bin/bash
# t5's 21:32 order: cg's converged state copied to D 3.010875, no max-norm cut, the gate at 3 calls; the branch check, then the replan if it passes
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274/I1153-mm5/frontier; F=$R/D3.010875h
Z=$R/D3.01090625cg/nh31090625cg_D3.010906_M320.npz
D0=2.0783661505638691805672821843333333333333333333333
[ -f "$Z" ] || { echo "$(date -u '+%H:%M:%S') chain: no start state $Z" >> $F/probe_stop.txt; exit 1; }
echo "$(date -u '+%H:%M:%S') launch h, 10 threads" >> $F/probe_stop.txt
THREADS=10 NICE=10 bash $S/pj2.sh $F/run.log $Z $F --D 3.010875 --Delta0 $D0 --tag nh310875h --threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8
J=$(ls $F/nh310875h_D3.0108*_M320.json); NZ=${J%.json}.npz
ok=$($HOME/Source/venv-1274/bin/python -I $S/chk_rp.py "$J" "$D0" "$NZ" 2>&1)
echo "$(date -u '+%H:%M:%S') chain check: $ok" >> $F/probe_stop.txt
case "$ok" in
  yes*) NICE=10 bash $S/pj2.sh $F/run_rp.out $NZ $F --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh310875hr --tol 1e-26 --floor_cut 10 --threads 10 ;;
  *) echo "$(date -u '+%H:%M:%S') chain: stop, the replan did not start ($ok)" >> $F/probe_stop.txt ;;
esac
