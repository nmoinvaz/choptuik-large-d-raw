# lane51.sh: solution 4 at D 7 on 64 points: the start from 48 points, solved to 1e-15 with the period kept, then the period free (prior 1e-3), equations to 1e-28
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; d=s4d7; R="--kc=200 --ks=400 --weak=170 --pass=1e-4"
./rtl6L regrid $d/b48.rts $d/r64.rts --M=64 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 --kc=200 --ks=400 > $d/r64.log 2>&1; echo "END rc $?" >> $d/r64.log
./rtl6L newton $d/r64.rts $d/b64.rts $R --fast=1 --tau_c=1e-8 --tol=1e-6 --noise=1e-12,1e-15 --iter=8 > $d/b64.log 2>&1; echo "END rc $?" >> $d/b64.log
./rtl6L newton $d/b64.rts $d/f64.rts $R --prior=1e-3 --tau_c=1e-8 --tol=1e-7 --noise=1e-15,1e-19,1e-23,1e-26,1e-28 --iter=12 > $d/f64.log 2>&1; echo "END rc $?" >> $d/f64.log
