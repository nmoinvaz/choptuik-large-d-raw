# kick7b.sh: solution 3 at D 7 on 64 points: the first start goes on from its 8 Jacobians; then kicks along the weakest directions, both ways
cd ~/Source/out-rt3start/k7; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot; R="--kc=160 --ks=320 --weak=170 --tau_c=1e-9 --pass=1e-4 --tol=1e-8"
$X newton out+.rts out+2.rts $R --iter=8 --noise=1e-19,1e-22,1e-26 > out+2.log 2>&1; echo "END rc $?" >> out+2.log
for s in "" -; do $X newton 7.rts weak$s.rts $R --iter=6 --noise=1e-12,1e-16,1e-19,1e-22,1e-26 --kick=${s}1e-4 > weak$s.log 2>&1; echo "END rc $?" >> weak$s.log; done
echo "END"
