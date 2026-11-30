#!/bin/bash
# D 100000 gated state ks 100600, paired alternating base / team (HP_TEAM=1), 8 threads, the bar's env
R=$HOME/Source/i1124
O=$R/raw/I1124-dh370/ab100k
ST=$R/state/jump_ks100600_ph.npz
E="HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 OPENBLAS_NUM_THREADS=1"
for i in 1 2 3; do
  $R/tools/run_resid.sh p_base$i $R/site_base $ST 100600 8 $O $E
  $R/tools/run_resid.sh p_team$i $R/site_team $ST 100600 8 $O $E HP_TEAM=1
done
echo "== done" > $O/chain.done
