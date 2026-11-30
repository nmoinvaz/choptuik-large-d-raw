#!/bin/bash
# D 6666 quick A/B: base, team (HP_TEAM=1), team off, each with the bar's env; then both team modes with HP_TRACE
R=$HOME/Source/i1124
O=$R/raw/I1124-dh370/ab6666
ST=$R/state/D6666_jump_ks7300.npz
E="HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 OPENBLAS_NUM_THREADS=1"
$R/tools/run_resid.sh a_base1 $R/site_base $ST 7300 8 $O $E
$R/tools/run_resid.sh a_team1 $R/site_team $ST 7300 8 $O $E HP_TEAM=1
$R/tools/run_resid.sh a_team0 $R/site_team $ST 7300 8 $O $E HP_TEAM=0
$R/tools/run_resid.sh a_base2 $R/site_base $ST 7300 8 $O $E
$R/tools/run_resid.sh a_team1_tr $R/site_team $ST 7300 8 $O $E HP_TEAM=1 HP_TRACE=$O/a_team1_tr.trace.tsv
$R/tools/run_resid.sh a_team0_tr $R/site_team $ST 7300 8 $O $E HP_TEAM=0 HP_TRACE=$O/a_team0_tr.trace.tsv
echo "== done" > $O/chain.done
