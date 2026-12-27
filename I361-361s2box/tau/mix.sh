#!/bin/bash
# the join wrapper with its new check: the 27 samples, a mix with sample 13 frozen at the window, and the control center
O=$HOME/Source/out-361s2box; J=$O/join; T=$O/tau; R=$T/j300b; mkdir -p $R/mix; P=$HOME/Source/venv-1326n/bin/python; cp $J/nk_box_join_curv_new.py $J/inner_conv/nk_box_join_curv_new.py
for f in $T/f300/*; do ln -sf $f $R/mix/$(basename $f); done; ln -sf $O/box10002/s27_13.npz $R/mix/s27_13.npz
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"; cd $J/inner_conv; export OPENBLAS_NUM_THREADS=2
run() { t=$1; d=$2; shift 2; nice -n 5 $P -u nk_box_join_curv_new.py join 0 1/10000 9 $d 90 41 27 $OPT --source=$J/nk_point_1dde7ce1c.py "$@" > $R/$t.log 2>&1; echo "$t rc $? $(date -u +%T)" >> $R/j.rc; }
run join $T/f300 & run mix $R/mix & run center $T/j300/center --mutate=center & wait; echo "mix end" >> $R/j.rc
