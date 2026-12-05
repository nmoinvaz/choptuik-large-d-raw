#!/bin/bash
W=~/Source/i1177f-dh370-work; T=~/Source/choptuik-1177f; R=~/Source/raw-pinned-1177f
for n in raw_ladder_predict8 raw_ladder_band raw_export_delta_all chain_front_fits; do bash ~/Source/i1185d-dh370-work/k2/run_prod2.sh $W/runs $T $n $R; done
echo done > $W/runs/A2.done
