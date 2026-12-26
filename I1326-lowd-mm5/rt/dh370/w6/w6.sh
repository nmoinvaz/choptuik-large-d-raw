# w6.sh: solution 4 at D 9 from the double-double converter's start, on 48 points
cd ~/Source/out-rt3start/w6; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot
$X resid 9dd.rts --kc=200 --ks=320 > resid_96.log 2>&1
$X regrid 9dd.rts start_48.rts --M=48 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 > regrid.log 2>&1
$X resid start_48.rts --kc=160 --ks=320 > resid_start.log 2>&1
R="--kc=160 --ks=320 --weak=128 --cut=3e-3 --fast=1 --tau_c=1e-9 --pass=1e-4 --tol=1e-8"
$X newton start_48.rts d2.rts $R --noise=1e-12,1e-19 --iter=2 > d2.log 2>&1; echo "END rc $?" >> d2.log
for f in d2.rts d2.rts.new; do [ -f $f ] && $X resid $f --kc=160 --ks=320 > resid_d2.log 2>&1; done
$X newton start_48.rts d9.rts $R --noise=1e-12,1e-19,1e-26 --iter=9 > d9.log 2>&1; echo "END rc $?" >> d9.log
for f in d9.rts d9.rts.new; do [ -f $f ] && $X resid $f --kc=160 --ks=320 > resid_d9.log 2>&1; done
