# w12.sh: solution 4 at D 9 from the repaired start, on 64 points, the constraint trusted to 1e-11; then from a start moved by 1e-5
cd ~/Source/out-rt3start/w6; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot
R="--kc=160 --ks=320 --weak=160 --fast=1 --tau_c=1e-11 --pass=1e-4 --tol=1e-8 --noise=1e-12,1e-19,1e-26"
$X newton b256_M64.rts h9.rts $R --iter=8 > h9.log 2>&1; echo "END rc $?" >> h9.log
$X resid h9.rts --kc=160 --ks=320 > resid_h9.log 2>&1
$X newton h9.rts hk9.rts $R --iter=8 --kick=1e-5 > hk9.log 2>&1; echo "END rc $?" >> hk9.log
