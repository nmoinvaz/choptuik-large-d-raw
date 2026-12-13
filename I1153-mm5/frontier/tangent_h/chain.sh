#!/bin/bash
# t5's 20:40 order, option (2): the tangent start at six steps around D 3.0109375
R=$HOME/Source/raw-1274; F=$R/I1153-mm5/frontier/tangent_h
cd $HOME/Source/choptuik-1153m/hp
Z=$R/I1153-mm5/frontier/D3.0109375c/nh3109375cf_D3.010937_M320.npz
date -u '+start %Y-%m-%d %H:%M:%S' > $F/run.log
/usr/bin/time -l nice -n ${NICE:-10} $HOME/Source/venv-1274/bin/python -B -u i1153/tangent_start.py $Z $F --D 3.0109453125,3.0109296875,3.010953125,3.010921875,3.01096875,3.01090625 --threads 10 --tag tanh >> $F/run.log 2>&1
rc=$?
date -u '+end %Y-%m-%d %H:%M:%S' >> $F/run.log; echo "job rc $rc" >> $F/run.log
