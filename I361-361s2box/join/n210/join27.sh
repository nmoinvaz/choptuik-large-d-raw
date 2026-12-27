#!/bin/bash
# the join of solution 2's box e in [0, 1/10000] from its 27 samples, with the control of the bound that must fail; center and inverse0 need their own samples
O=$HOME/Source/out-361s2box; J=$O/join; DIR=$O/box10002; P=$HOME/Source/venv-1326n/bin/python
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
n=$(ls $DIR/s27_?.npz $DIR/s27_??.npz | wc -l); echo "samples $n" > $J/j.rc; [ "$n" = 27 ] || { echo "not 27" >> $J/j.rc; exit 1; }
cd $J/inner_conv || exit 1
one() { local m=$1 a=""; [ "$m" = join ] || a="--mutate=$m"
  OPENBLAS_NUM_THREADS=3 nice -n 5 /usr/bin/time -v $P -u nk_box_join_curv.py join 0 1/10000 9 $DIR 90 41 27 $OPT --source=$J/nk_point_1dde7ce1c.py $a > $J/$m.log 2>&1; echo "$m rc $? $(date -u +%T)" >> $J/j.rc; }
one join
one curv
echo "join27 end" >> $J/j.rc
