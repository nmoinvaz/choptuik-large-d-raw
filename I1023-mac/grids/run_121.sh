#!/bin/bash
# The 32 x 121 part of #1023's three-grid test, one process at a time (from the raw checkout's root):
#   bash I1023-mac/grids/run_121.sh WORKTREE
WT="$1"
G=I1023-mac/grids
PY="nice -n 10 /Users/nathan/venv-314/bin/python"
C=I951-win/solves/k0c_D40_mutnorows_D40.0201_32x121.npz
P=I1023-mac/P_c24.npz
Q=I1018-win/Q_c24.npz
# rt_xcount: T1_c24's first 12 starts (the estimates compared across grids), and --save_P against P_c24.npz
$PY $WT/solver/rt/rt_xcount.py I1006-win/x/T1_c24.npz --first 12 --out $G/x/T1_c24_first12.json \
    > $G/logs/xcount_121_first12.log 2>&1
echo $? > $G/logs/xcount_121_first12.exit
$PY $WT/solver/rt/rt_xcount.py I1006-win/x/T1_c24.npz --save_P $G/P_c24_check.npz > $G/logs/xcount_121_saveP.log 2>&1
$PY -c "import numpy as np; a = np.load('$G/P_c24_check.npz')['q']; b = np.load('$P')['q']; \
print('save_P against P_c24.npz: shape', a.shape, b.shape, 'bit for bit', a.shape == b.shape and bool((a == b).all()))" \
    >> $G/logs/xcount_121_saveP.log 2>&1
for k in 0 1; do
  for d in 3e-17 3e-16; do
    $PY $WT/solver/rt/rt_perturb.py $C $G/states/c121_q${k}_d$d.npz --dir $Q --dir_k $k --delta $d >> $G/logs/perturb_121.log 2>&1
  done
done
bash $G/run_rt.sh $WT H0_121 $C --q $P --q_k all --ref $C
for k in 0 1; do
  for d in 3e-17 3e-16; do
    bash $G/run_rt.sh $WT H121_q${k}_$d $G/states/c121_q${k}_d$d.npz --q $P --q_k all --ref $C
  done
done
$PY $WT/solver/rt/rt_held_map.py . I1023-mac/runs/runs.jsonl $P H4q,H5q,H1q,H2q --floor H0q \
    --predict $G/runs/runs.jsonl:H121_q0_3e-17,H121_q0_3e-16,H121_q1_3e-17,H121_q1_3e-16 > $G/logs/map_121.log 2>&1
echo $? > $G/logs/map_121.exit
# the unfolding control: seed 1024
bash $G/run_rt.sh $WT H0s_121 $C --q $P --q_k all --ref $C --unfold_seed 1024
bash $G/run_rt.sh $WT Hs_121_P0 I1023-mac/states/c_P0_d1e-17.npz --q $P --q_k all --ref $C --unfold_seed 1024
bash $G/run_rt.sh $WT Hs_121_P1 I1023-mac/states/c_P1_d1e-17.npz --q $P --q_k all --ref $C --unfold_seed 1024
bash $G/run_rt.sh $WT Hs_121_q1 I1022-win/states/c_q1_d1e-17.npz --q $P --q_k all --ref $C --unfold_seed 1024
bash $G/run_rt.sh $WT Hs_121_q0 I1022-win/states/c_q0_d1e-17.npz --q $P --q_k all --ref $C --unfold_seed 1024
$PY $WT/solver/rt/rt_held_map.py . $G/runs/runs.jsonl $P Hs_121_P0,Hs_121_P1,Hs_121_q1,Hs_121_q0 --floor H0s_121 \
    > $G/logs/map_121_seed1024.log 2>&1
echo $? > $G/logs/map_121_seed1024.exit
date -u '+%Y-%m-%d %H:%M:%S 121 done' >> $G/logs/perturb_121.log
