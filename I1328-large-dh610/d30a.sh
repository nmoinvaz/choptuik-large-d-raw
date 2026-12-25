#!/bin/bash
# d30a.sh: cure 2 with the falling cut, D 30.07 pilot from the mapped state, then its perturbed start
cd ~/Source/out-1328d; ./build.sh d > log/build_d.log 2>&1; tail -30 log/build_d.log; C=~/Source/out-rtC
A="--prec=d --weak=140 --iter=8 --cut=1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10,1e-11,1e-12,1e-13,1e-14,1e-15,1e-16"
./cut.sh d d30 $C/hs2/d30n_M32.rts st/d30_cut.rts $A --keep=st/d30_stage.rts
