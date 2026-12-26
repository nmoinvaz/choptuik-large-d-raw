# x8.sh D: solution 4 at D from the extrapolated start p6_D.rts, on 48 points, the rows tightened in four calls, each with the last one's state as its prior
cd ~/Source/out-rt3start/x7; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=~/Source/out-rt3start/target/quick/rtshoot; D=$1; IN=p6_$D.rts
R="--kc=160 --ks=320 --weak=130 --fast=1 --pass=1e-2"
i=0
while read tau prior noise; do i=$((i+1))
  $X newton $IN l${i}_$D.rts $R --tau_c=$tau --prior=$prior --noise=$noise --tol=$(python3 -c "print($prior*1e-2)") --iter=8 > l${i}_$D.log 2>&1; echo "END$i rc $?" >> l${i}_$D.log
  [ -f l${i}_$D.rts ] || break; IN=l${i}_$D.rts
done <<L
1e-4 1e-2 1e-4,1e-6
1e-6 1e-3 1e-7,1e-9
1e-8 1e-4 1e-10,1e-12,1e-15
1e-9 1e-5 1e-15,1e-19,1e-23,1e-26
L
echo "END all" > l_$D.log
