#!/bin/bash
cd ~/Source/out-1328d; C=~/Source/choptuik-large-d-raw/T140-win/chain_d6; c() { for d in $*; do printf "$C/anm_pin3_D$d.0000.npz,"; done; }
bash scratch/bench_r.sh r100_A bench/rt100_A.rts --prec=q --chord=1e-20 --weak=72 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-10,1e-14,1e-18,1e-22,1e-30,1e-36,1e-40,1e-44,1e-48,1e-20 --inner=1e-20
bash scratch/bench_g2.sh g100_A 100.0 "$(c 94 95 96 97 98 99 101 102 103 104 105 106)" 8 820 146 5,7,9,11,13,15
