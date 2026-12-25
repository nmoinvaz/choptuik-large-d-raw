#!/bin/bash
# checks.sh BIN NAME D WHAT... : at a solved point of a walk: p (its state changed by 1e-6), 24, 48 (another M), 0 (as p, nothing left out)
cd ~/Source/out-1328d; b=$1 n=$2 d=$3; shift 3; s=st/${n}_${d}_qd.rts
S=1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14 L=${L:-1e-17,1e-20,1e-23,1e-26,1e-29,1e-32,1e-35,1e-38}
for k in "$@"; do
    t=${n}_${d}_$k f=$s x=""
    case $k in
    p) x=--perturb=1e-6 ;;
    0) ./cut.sh $b ${t}_dd $s st/$t.rts --prec=d --weak=8 --iter=12 --cut=1e-90 --perturb=1e-6; ./cut.sh $b ${t}_qd $s st/$t.rts --prec=q --weak=8 --iter=8 --cut=1e-90 --perturb=1e-6; continue ;;
    *) f=st/${t}_p.rts; bin/rtshoot-$b regrid $s $f --M=$k ;;
    esac
    ./cut.sh $b ${t}_dd $f st/${t}_dd.rts --prec=d --weak=$([ $k = 48 ] && echo 180 || echo 110) --iter=12 --cut=$S $x
    ./cut.sh $b ${t}_qd st/${t}_dd.rts st/${t}_qd.rts --prec=q --weak=$([ $k = 48 ] && echo 110 || echo 66) --iter=8 --cut=$L --dirs=log/dirs_$t.csv
done
