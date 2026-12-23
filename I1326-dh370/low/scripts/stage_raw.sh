#!/bin/bash
# copy the run's outputs into the raw worktree's I1326-dh370/low/
O=$HOME/Source/out-1326m; T=$HOME/Source/rawpush.1326/I1326-dh370/low
mkdir -p $T/walk $T/rates_D250 $T/rates_D100 $T/known $T/scripts
for d in $O/walk5/* $O/walk6/*; do [ -d $d ] || continue; n=$(basename $d); mkdir -p $T/walk/$n; cp -r $d/. $T/walk/$n/; done
cp $O/rates/{scan.jsonl,roots.csv,roots.log,scanA.log,scanB.log,ctl_known.log,ctl_mut.log,pilot.log,run.sh} $T/rates_D250/ 2>/dev/null
cp -r $O/rates/d100/. $T/rates_D100/ 2>/dev/null
cp $O/forecast.md $O/meet.py $O/meet_*.txt $O/meet_*.json $T/
cp $O/walk5.sh $O/walk6.sh $O/startF.py $O/stage_raw.sh $T/scripts/
cp $O/known/D100_h13_M32.npz $T/known/
find $T -size +90M
mkdir -p $T/cond $T/known $T/degsel $T/scripts
cp -r $O/cond/. $T/cond/
for d in $O/degsel*/; do n=$(basename $d); mkdir -p $T/degsel/$n; cp -r $d/. $T/degsel/$n/; done
cp $O/degsel.sh $O/free21.py $O/free21_D80*.log $O/states16.txt $T/scripts/ 2>/dev/null
cp -r $O/known/. $T/known/
cat > $T/COND_README.txt <<'EOT'
cond/ holds the form S Jacobian (D fixed) singular values and the Delta gain of the second and the known solution at
D 100, 80, 65 / 100, 80, 74. They cannot serve as fold signs: the weakest singular values are junk (1e-25 to 1e-17, Delta
component below 1e-3) and the Delta gain varies 1e17 to 1e25 with no trend, in the known solution as much as in the second.
EOT
find $T -size +90M
find $T -type f | tr 'A-Z' 'a-z' | sort | uniq -d
