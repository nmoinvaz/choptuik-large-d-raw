#!/bin/bash
# loop145.sh: D 145 from the walk's prediction, strong solve then one round of the loop
cd ~/Source/out-1328d; export T=4
bin/rtshoot-q predict st/n_145_q.rts $(grep -v n_140 walk/n.txt | tail -14) --to=145 --by=D^-1/2 --taper=7 || exit 1
./cut.sh q n_145_s0 st/n_145_q.rts st/n_145_s0.rts --prec=q --chord=1e-20 --weak=80 --iter=5 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-10,1e-14 || exit 1
./lift2.sh 145 1e-28 1 st/n_145_s0.rts b
