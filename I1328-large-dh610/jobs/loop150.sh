#!/bin/bash
# loop150.sh: D 140's round with harmonic 2.5, then D 150 from the prediction by the same loop
cd ~/Source/out-1328d; export T=4
./lift2.sh 140 1e-34 1 st/n_140_b2_qd.rts c
{ grep -v n_140 walk/n.txt | tail -9; echo st/n_140_c1_qd.rts; } > walk/n150.txt
bin/rtshoot-q predict st/n_150_q.rts $(cat walk/n150.txt) --to=150 --by=D^-1/2 --taper=7 || exit 1
./cut.sh q n_150_s0 st/n_150_q.rts st/n_150_s0.rts --prec=q --chord=1e-20 --weak=80 --iter=5 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-10,1e-14 || exit 1
./lift2.sh 150 1e-32 2 st/n_150_s0.rts b
./lift2.sh 150 1e-35 1 st/n_150_b2_qd.rts c
