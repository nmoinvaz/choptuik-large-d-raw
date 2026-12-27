#!/bin/bash
# solution 2's box joined from the 27 samples with H frozen above 300: the join, the control of the second derivative's bound, and the two controls with a planted sample 26
O=$HOME/Source/out-361s2box; J=$O/join; T=$O/tau; DIR=$T/f300; P=$HOME/Source/venv-1326n/bin/python; R=$T/j300; mkdir -p $R
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
n=$(ls $DIR/s27_?.npz $DIR/s27_??.npz | wc -l); good=$(grep -c "^s[0-9]*  rc 0" $T/f300.rc); ctl=$(grep -c "^s13 freeze rc 1" $T/f300.rc)
echo "samples $n, good $good, control $ctl" > $R/j.rc; [ "$n" = 27 ] && [ "$good" = 27 ] && [ "$ctl" = 1 ] || { echo "not complete" >> $R/j.rc; echo "join300 end" >> $R/j.rc; exit 1; }
for f in $O/box10002/*; do b=$(basename $f); case $b in s27_*.npz) ;; *) ln -sf $f $DIR/$b;; esac; done
for m in center inverse0; do D=$R/$m; mkdir -p $D
  for f in $DIR/*; do b=$(basename $f); case $b in s27_*.npz) i=${b#s27_}; i=${i%.npz}; [ $i = 26 ] || ln -sf $f $D/s27_$i$m.npz;; *) ln -sf $f $D/$b;; esac; done
  ln -sf $O/joinctl/s27_26$m.npz $D/s27_26$m.npz; echo "$m samples $(ls $D/s27_*$m.npz | wc -l)" >> $R/j.rc; done
cd $J/inner_conv || exit 1; export J P OPT R DIR
one() { m=$1; a=""; d=$DIR; [ $m = join ] || a="--mutate=$m"; case $m in center|inverse0) d=$R/$m;; esac
  OPENBLAS_NUM_THREADS=2 nice -n 5 /usr/bin/time -v $P -u nk_box_join_curv.py join 0 1/10000 9 $d 90 41 27 $OPT --source=$J/nk_point_1dde7ce1c.py $a > $R/$m.log 2>&1; echo "$m rc $? $(date -u +%T)" >> $R/j.rc; }
export -f one; printf '%s\n' join curv center inverse0 | xargs -P 2 -I{} bash -c 'one {}'
echo "join300 end" >> $R/j.rc
