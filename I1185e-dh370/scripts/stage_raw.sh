#!/bin/bash
# stage_raw.sh: gather the I1185e-dh370 folder into ~/Source/i1185e-raw-stage (run once the node run and the rebuild are done)
S=~/Source/i1185e-raw-stage/I1185e-dh370; A=~/Source/i1185d-dh370-work; B=~/Source/i1185e-dh370-work
mkdir -p $S/runs $S/pilot $S/rebuild $S/checks $S/probes $S/scripts $S/amp_pilot $S/amp_node $S/amp_test
cp -a $A/rd/runs8/. $S/runs/
cp -a $A/pilot7/. $S/pilot/; mkdir -p $S/pilot/second; cp -a $A/pilot7b/. $S/pilot/second/
cp -a $A/rb7c/. $S/rebuild/rb7c/ 2>/dev/null || { mkdir -p $S/rebuild/rb7c; cp -a $A/rb7c/. $S/rebuild/rb7c/; }; for r in rb8b rb8c; do mkdir -p $S/rebuild/$r; cp -a $A/$r/. $S/rebuild/$r/; done
cp -a $A/checks7/. $S/checks/; mkdir -p $S/checks/checks8; cp -a $A/checks8/. $S/checks/checks8/
cp -a $B/probe/. $S/probes/
cp -a $B/amptest/. $S/amp_test/
cp -a ~/Source/raw-run-1185e/I1185e-dh370/amp_pilot/. $S/amp_pilot/
cp -a ~/Source/raw-run-1185e/I1185e-dh370/amp_node/. $S/amp_node/
cp -a $B/cmp_node.py $A/k2/run_prod2.sh $A/k2/summ.py $B/run_amp_pilots.sh $B/stage_raw.sh $S/scripts/
cp -a $A/pinned_build.log $S/scripts/ 2>/dev/null
cp ~/Source/raw-run-1185e/I1185e-dh370/README.md $S/README.md
du -sh $S; find $S -size +90M
