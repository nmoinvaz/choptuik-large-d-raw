#!/bin/bash
cd ~/Source/out-1328d; C=~/Source/out-rtC/sol; H=~/Source/out-rtC/hs2; S=1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10
wait-arriba log -p '^rc|refus' log/cut_d30q.log
./cut.sh e p10 $C/d10_M32.rts st/p10.rts --prec=d --weak=100 --iter=10 --cut=$S --perturb=1e-7
./cut.sh e p20 $C/d20_M32.rts st/p20.rts --prec=d --weak=100 --iter=10 --cut=$S,1e-12,1e-14,1e-16 --perturb=1e-7
