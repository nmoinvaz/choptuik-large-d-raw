#!/bin/bash
# #1177 B3/B4: sv.py at kfreeze 3 on the three pilot final states and the D 250 ladder state, 3 threads each, in parallel
{
T=$HOME/Source/raw-i1177/I1177-mm5/tools
for d in 255.05502977642467 258.06797467813294 259.89943950473935; do SUF=_kf3 bash $T/run_sv1177.sh $d 3 --kfreeze 3 & done
mkdir -p $HOME/Source/raw-i1177/I1177-mm5/D250
STATE=$HOME/Source/raw-i1177/I1177-mm5/inputs/D250_h31.npz SUF=_kf3 bash $T/run_sv1177.sh 250 3 --kfreeze 3 &
wait
echo "sv_all rc 0 $(date -u "+%Y-%m-%d %H:%M:%S") UTC" >> $HOME/Source/raw-i1177/I1177-mm5/sv_all.log
exit
}
