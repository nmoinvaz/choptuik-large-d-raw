#!/bin/bash
# step 1 of t5's 18:28 order: planted (D 3.011, truth nh3110f) and real (D 3.010875) in one call. THREADS from the lane that ended.
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274; F=$R/I1153-mm5/frontier/tangent
cd $HOME/Source/choptuik-1153m/hp
Z=$F/../D3.0109375c/nh3109375cf_D3.010937_M320.npz
T=$R/I1153-dh610/nh/D3.0110f/nh3110f_D3.0110_M320.npz
[ -f "$T" ] || T=$HOME/Source/i1274-scratch/states/Z1_nh3110f.npz
echo "truth $T" > $F/chain1.out
date -u '+start %Y-%m-%d %H:%M:%S' > $F/run1.log
/usr/bin/time -l nice -n ${NICE:-10} $HOME/Source/venv-1274/bin/python -B -u i1153/tangent_start.py $Z $F --D 3.011,3.010875 --Delta0=,2.0783657248774486745200736926125732060933282014211 --truth $T --threads ${THREADS:-10} --tag tan3109375 >> $F/run1.log 2>&1
rc=$?
date -u '+end %Y-%m-%d %H:%M:%S' >> $F/run1.log; echo "job rc $rc" >> $F/run1.log
