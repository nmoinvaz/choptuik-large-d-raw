# w11.sh: solution 4 at D 9 from the repaired start, on 48 points: a solve, then the same from a start moved by 1e-5
cd ~/Source/out-rt3start/w6; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot
R="--kc=160 --ks=320 --weak=128 --cut=3e-3 --fast=1 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --noise=1e-12,1e-19,1e-26"
$X newton b256.rts g9.rts $R --iter=8 > g9.log 2>&1; echo "END rc $?" >> g9.log
$X resid g9.rts --kc=160 --ks=320 > resid_g9.log 2>&1
$X newton g9.rts k9.rts $R --iter=8 --kick=1e-5 > k9.log 2>&1; echo "END rc $?" >> k9.log
