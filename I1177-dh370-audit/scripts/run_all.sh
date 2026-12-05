#!/bin/bash
# run_all.sh: the eighth predict run of the band and the runs that read the rebuilt table, under the audit at the branch head
W=~/Source/i1177f-dh370-work; T=~/Source/choptuik-1177f; R=~/Source/raw-pinned-1177f
P=~/Source/i1185d-dh370-work/k2/run_prod2.sh
chainA() { for n in raw_ladder_predict8 raw_ladder_band raw_export_delta_all chain_front_fits; do bash $P $W/runs $T $n $R; done; echo done > $W/runs/A.done; }
chainB() { for n in track_c_real track_c_fold_run; do bash $P $W/runs $T $n $R; done; echo done > $W/runs/B.done; }
chainA & chainB & wait
echo done > $W/runs/ALLDONE
