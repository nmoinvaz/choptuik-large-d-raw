#!/bin/bash
# solution 2's box: tau and the ellipse bound of every sample with H frozen above 300; first the middle sample, which holds the ellipses, and its control
O=$HOME/Source/out-361s2box; T=$O/tau; DIR=$O/box10002; P=$HOME/Source/venv-1326n/bin/python; OUT=$T/f300
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
mkdir -p $OUT $T/ctl; cd $O/join/inner_conv || exit 1; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 OUT P DIR OPT T
one() { local i=$1 m=$2 out=$OUT log=$T/f300_$1.log a=""; [ -z "$m" ] || { a="--mutate=$m"; out=$T/ctl; log=$T/f300_$1_$m.log; }
  nice -n 6 $P -u nk_box_tau.py 0 1/10000 9 $DIR 90 41 27 $i $out $OPT --freeze=300 $a > $log 2>&1; echo "s$i $m rc $? $(date -u +%T)" >> $T/f300.rc; }
export -f one
printf '%s\n' "13 " "13 freeze" 6 0 23 26 $(seq 1 5) $(seq 7 12) $(seq 14 22) 24 25 | xargs -P 4 -I{} bash -c 'one {}'
echo "f300 end" >> $T/f300.rc
