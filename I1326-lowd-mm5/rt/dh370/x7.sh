# x7.sh: solution 4 at D 7.5, 7 and 6.5: starts extrapolated from the 48-point states of D 9 (clean), 10, 12, 13, 14, 16 in 1/D; residual of each, then a solve on 48 points
mkdir -p ~/Source/out-rt3start/x7; cd ~/Source/out-rt3start/x7; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot; W=../w4/s4/M48
cp ../w6/n48.rts 9.rts
for D in 8.5 7.5 7 6.5; do
  $X predict p5_$D.rts 9.rts $W/10.rts $W/12.rts $W/13.rts $W/14.rts --to=$D --by=1/D > p5_$D.log 2>&1
  $X predict p6_$D.rts 9.rts $W/10.rts $W/12.rts $W/13.rts $W/14.rts $W/16.rts --to=$D --by=1/D > p6_$D.log 2>&1
  for p in p5 p6; do $X resid ${p}_$D.rts --kc=160 --ks=320 > r_${p}_$D.log 2>&1; done
done; echo "END rc $?" > pred.log
R="--kc=160 --ks=320 --weak=130 --fast=1 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --noise=1e-12,1e-19,1e-26"
for D in 7.5 7; do $X newton p6_$D.rts s6_$D.rts $R --iter=10 > s6_$D.log 2>&1; echo "END rc $?" >> s6_$D.log; done
