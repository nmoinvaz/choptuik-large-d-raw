#!/bin/bash
# The held runs on one grid of #1023's three-grid test, one process at a time:
#   bash I1023-mac/grids/run_grid.sh WORKTREE N      (from the raw checkout's root; needs grids/x/X_N.npz)
# rt_xcount -> P_N.npz, rt_perturb -> the moved starts, then H0_N, H<N>_P<k> (k < d) at 1e-17, H<N>_P0_16, the map.
WT="$1"; N="$2"
G=I1023-mac/grids
PY="nice -n 10 /Users/nathan/venv-314/bin/python"
C=$G/states/U0_$N.npz
$PY $WT/solver/rt/rt_xcount.py $G/x/X_$N.npz --save_P $G/P_$N.npz --out $G/x/X_$N.json > $G/logs/xcount_$N.log 2>&1
echo $? > $G/logs/xcount_$N.exit
d=$($PY -c "import numpy as np; print(len(np.load('$G/P_$N.npz')['q']))")
echo "d $d" >> $G/logs/xcount_$N.log
for k in $(seq 0 $((d - 1))); do
  $PY $WT/solver/rt/rt_perturb.py $C $G/states/c${N}_P${k}_d1e-17.npz --dir $G/P_$N.npz --dir_k $k --delta 1e-17 \
      >> $G/logs/perturb_$N.log 2>&1
done
$PY $WT/solver/rt/rt_perturb.py $C $G/states/c${N}_P0_d1e-16.npz --dir $G/P_$N.npz --dir_k 0 --delta 1e-16 \
    >> $G/logs/perturb_$N.log 2>&1
bash $G/run_rt.sh $WT H0_$N $C --q $G/P_$N.npz --q_k all --ref $C
tags=""
for k in $(seq 0 $((d - 1))); do
  bash $G/run_rt.sh $WT H${N}_P$k $G/states/c${N}_P${k}_d1e-17.npz --q $G/P_$N.npz --q_k all --ref $C
  tags="$tags${tags:+,}H${N}_P$k"
done
bash $G/run_rt.sh $WT H${N}_P0_16 $G/states/c${N}_P0_d1e-16.npz --q $G/P_$N.npz --q_k all --ref $C
$PY $WT/solver/rt/rt_held_map.py . $G/runs/runs.jsonl $G/P_$N.npz $tags --floor H0_$N > $G/logs/map_$N.log 2>&1
echo $? > $G/logs/map_$N.exit
date -u '+%Y-%m-%d %H:%M:%S grid done' >> $G/logs/perturb_$N.log
