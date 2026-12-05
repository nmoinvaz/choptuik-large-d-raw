#!/bin/bash
# #1177 pilot: form-S full solves by #1087's ladder recipe (pinned tools, kernel d40a9c62 + ks_gate 3b3bfc60) at three
# D of #603's band rows, hardest first; the other two start only if the first job ends with rc 0
{
R=$HOME/Source/raw-i1177/I1177-mm5
SRC87=$HOME/Source/raw-i1087/I1087-mm5
echo "pilot start $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $R/pilot.log
bash $R/tools/run_point.sh 259.89943950473935 4; rc=$?
echo "D 259.8994 rc $rc $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $R/pilot.log
if [ $rc -ne 0 ]; then echo "pilot rc $rc: stopped after the hardest point" >> $R/pilot.log; exit; fi
bash $R/tools/run_point.sh 255.05502977642467 3 & p1=$!
bash $R/tools/run_point.sh 258.06797467813294 3 & p2=$!
wait $p1; r1=$?; wait $p2; r2=$?
echo "D 255.055 rc $r1, D 258.068 rc $r2 $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $R/pilot.log
echo "pilot rc 0 $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $R/pilot.log
exit
}
