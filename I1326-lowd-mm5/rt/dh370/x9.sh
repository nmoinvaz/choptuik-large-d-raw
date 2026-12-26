# x9.sh IN.rts OUT.rts [OPTIONS]: a solve of solution 4 on 48 points, stages 1e-12 to 1e-26
cd ~/Source/out-rt3start/x7; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot; I=$1; O=$2; shift 2
$X newton $I $O --kc=160 --ks=320 --weak=130 --fast=1 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --noise=1e-12,1e-19,1e-26 --iter=8 "$@" > ${O%.rts}.log 2>&1; echo "END rc $?" >> ${O%.rts}.log
