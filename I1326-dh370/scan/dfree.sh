#!/bin/bash
# dfree.sh D M STATE32 THREADS [K...]: lift the M 32 mob 1 state of D to M (k13), then the kfreeze ladder to none (default 21 29 37 45 none), stops at a failure
D=$1; M=$2; S=$3; TH=$4; shift 4; KS=${@:-21 29 37 45 none}
R=~/Source/rawpush.1326d/I1326-dh370/scan/full
~/Source/out-1326d/lift.sh $D $S 1 200 $M 13 dd qd 1e-26 $TH
L=$R/lift/M${M}_k13_D$D/jump_s_D$D.0000.npz; [ -f $L ] || L=$(ls $R/lift/M${M}_k13_D$D/jump_s_D$D*.npz | head -1)
grep -q "converged;" ~/Source/out-1326d/logs/lift_M${M}_k13_D$D.log && ! grep -q "NOT converged" ~/Source/out-1326d/logs/lift_M${M}_k13_D$D.log || { echo "M${M}_k13_D$D FAILED" >> ~/Source/out-1326d/logs/lift_all.log; exit 1; }
~/Source/out-1326d/kchain.sh $D $M $L 1 200 $TH dd qd 1e-26 $KS
