# w13.sh: solution 4 at D 9 on 64 points: go on from h9.rts; then from a start moved by 1e-5
cd ~/Source/out-rt3start/w6; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot
R="--kc=160 --ks=320 --weak=160 --fast=1 --tau_c=1e-11 --pass=1e-4 --tol=1e-8 --noise=1e-12,1e-19,1e-26"
$X newton h9.rts i9.rts $R --iter=6 > i9.log 2>&1; echo "END rc $?" >> i9.log
$X resid i9.rts --kc=160 --ks=320 > resid_i9.log 2>&1
$X newton i9.rts ik9.rts $R --iter=12 --kick=1e-5 > ik9.log 2>&1; echo "END rc $?" >> ik9.log
