#!/bin/bash
# start check (--it_max 0, 2 threads), the pilot if |F| reads 1.5e-2 to 2.5e-2 with 2366 steps, the branch check, then the replan if it passes
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274/I1153-mm5/frontier; F=$R/D3.01090625c
Z=$R/D3.0109375c/nh3109375cf_D3.010937_M320.npz
D0=2.0788500876252843102322968155831369690311748051067
NICE=15 bash $S/pj2.sh $F/chk/chk.log $Z $F/chk --D 3.01090625 --Delta0 $D0 --tag chk --threads 2 --it_max 0
f=$(grep -o "state 0: |F| [0-9.e+-]*" $F/chk/chk.log | awk '{print $4}')
if [ -n "$f" ] && awk -v f="$f" 'BEGIN{exit !(f>=1.5e-2 && f<=2.5e-2)}' && grep -q "2366 tilted steps" $F/chk/chk.log; then
  echo "$(date -u '+%H:%M:%S') start check |F| $f, 2366 steps: launch" >> $F/probe_stop.txt
  bash $S/pj2.sh $F/run.log $Z $F --D 3.01090625 --Delta0 $D0 --tag nh31090625c --threads 8 --tol 1e-26 --min_cut 2 --it_max 8
  J=$(ls $F/nh31090625c_D3.0109*_M320.json); NZ=${J%.json}.npz
  ok=$($HOME/Source/venv-1274/bin/python -I $S/chk_rp.py "$J" "$D0" "$NZ" 2>&1)
  echo "$(date -u '+%H:%M:%S') chain check: $ok" >> $F/probe_stop.txt
  case "$ok" in
    yes*) NICE=10 bash $S/pj2.sh $F/run_rp.out $NZ $F --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh31090625cf --tol 1e-26 --floor_cut 10 --threads 8 ;;
    *) echo "$(date -u '+%H:%M:%S') chain: stop, the replan did not start ($ok)" >> $F/probe_stop.txt ;;
  esac
else
  echo "$(date -u '+%H:%M:%S') start check |F| '$f' or steps off (1.5e-2 to 2.5e-2, 2366): stop" >> $F/probe_stop.txt
fi
