#!/bin/bash
cd ~/Source/out-1328d; ./build.sh e > log/build_e.log 2>&1; tail -3 log/build_e.log
C=~/Source/out-rtC/sol; H=~/Source/out-rtC/hs2
S=1e-1,1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10
./cut.sh e p10 $C/d10_M32.rts st/p10.rts --prec=d --weak=120 --iter=8 --cut=$S --perturb=1e-7
./cut.sh e p10m $C/d10_M32.rts st/p10m.rts --prec=d --weak=120 --iter=8 --cut=$S --perturb=1e-9 --mutate=strong
./cut.sh e d30q st/d30_cut.rts st/d30_q.rts --prec=q --weak=40 --iter=6 --cut=1e-17,1e-18,1e-19,1e-20,1e-21,1e-22,1e-23,1e-24,1e-25,1e-26,1e-27,1e-28,1e-29,1e-30,1e-31 --keep=st/d30q_stage.rts
