#!/bin/bash
# run_all.sh: the runs of the #1177 rebuild, one after the other under the audit (run 5 of predict.py ran first as the pilot)
W=~/Source/i1177r-dh370-work; T=~/Source/choptuik-1177r; R=~/Source/raw-pinned-1177r
for n in raw_ladder_predict raw_ladder_predict2 raw_ladder_predict3 raw_ladder_predict4 raw_ladder_predict6 raw_ladder_predict7 raw_ladder_band raw_export_delta_all track_c_real track_c_fold_run chain_front_fits; do
  bash ~/Source/i1185d-dh370-work/k2/run_prod2.sh $W/runs $T $n $R
done
echo done > $W/runs/ALLDONE
