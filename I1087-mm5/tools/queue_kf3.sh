#!/bin/bash
# #1087: sv.py at kfreeze 3 on D's final state once its kfreeze-23 run (sv/sv.log) has ended
{
D=$1
L=$HOME/Source/raw-i1087/I1087-mm5/D$D/sv/sv.log
while ! grep -q "job rc" $L 2>/dev/null; do sleep 30; done
SUF=_kf3 bash $HOME/Source/raw-i1087/I1087-mm5/tools/run_sv.sh $D 3 --kfreeze 3
exit
}
