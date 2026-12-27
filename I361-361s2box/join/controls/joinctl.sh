#!/bin/bash
# the two controls of the join: every sample is the real one but number 26, which has the wrong center or the wrong inverse; both must not close
O=$HOME/Source/out-361s2box; J=$O/join; P=$HOME/Source/venv-1326n/bin/python; R=$O/joinctl
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
for m in center inverse0; do
  D=$R/$m; mkdir -p $D
  for f in $O/box10002/*; do b=$(basename $f); case $b in s27_*.npz) i=${b#s27_}; i=${i%.npz}; [ $i = 26 ] || ln -sf $f $D/s27_$i$m.npz;; *) ln -sf $f $D/$b;; esac; done
  cp $R/s27_26$m.npz $D/; echo "$m samples $(ls $D/s27_*$m.npz | wc -l)" >> $R/ctl.rc
done
cd $J/inner_conv || exit 1
for m in center inverse0; do
  OPENBLAS_NUM_THREADS=3 nice -n 5 /usr/bin/time -v $P -u nk_box_join_curv.py join 0 1/10000 9 $R/$m 90 41 27 $OPT --source=$J/nk_point_1dde7ce1c.py --mutate=$m > $R/$m.log 2>&1; echo "$m rc $? $(date -u +%T)" >> $R/ctl.rc
done
echo "joinctl end" >> $R/ctl.rc
