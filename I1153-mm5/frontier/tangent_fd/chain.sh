#!/bin/bash
# t5's 19:55 order: the step 1 call of ../tangent/ with --fd 1e-7
R=$HOME/Source/raw-1274; F=$R/I1153-mm5/frontier/tangent_fd
cd $HOME/Source/choptuik-1153m/hp
Z=$F/../D3.0109375c/nh3109375cf_D3.010937_M320.npz
T=$R/I1153-dh610/nh/D3.0110f/nh3110f_D3.0110_M320.npz
[ -f "$T" ] || T=$HOME/Source/i1274-scratch/states/Z1_nh3110f.npz
echo "truth $T" > $F/chain.out
date -u '+start %Y-%m-%d %H:%M:%S' > $F/run.log
/usr/bin/time -l nice -n ${NICE:-10} $HOME/Source/venv-1274/bin/python -B -u i1153/tangent_start.py $Z $F --D 3.011,3.010875 --Delta0=,2.0783657248774486745200736926125732060933282014211 --truth $T --fd 1e-7 --threads 10 --tag tanfd >> $F/run.log 2>&1
rc=$?
date -u '+end %Y-%m-%d %H:%M:%S' >> $F/run.log; echo "job rc $rc" >> $F/run.log
