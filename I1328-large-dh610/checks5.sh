#!/bin/bash
# checks3.sh BIN NAME D WHAT... : checks.sh with the cuts of walk5.sh: double-double stages, then quad-double ones to 1e-36 and the last cut 1e-20
cd ~/Source/out-1328d; b=$1 n=$2 d=$3; shift 3; s=st/${n}_${d}_qd.rts
S=${S:-1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14} L=${L:-1e-14,1e-17,1e-20,1e-23,1e-26,1e-30,1e-34,1e-36,1e-20}
for k in "$@"; do
    t=${n}_${d}_$k f=$s x="" w=1
    case $k in
    p) x=--perturb=${E:-1e-6} ;;
    0) ./cut.sh $b ${t}_dd $s st/$t.rts --prec=d --weak=8 --iter=8 --cut=1e-90 --perturb=${E:-1e-6}; ./cut.sh $b ${t}_qd $s st/$t.rts --prec=q --weak=8 --iter=6 --cut=1e-90 --perturb=${E:-1e-6}; continue ;;
    *) f=st/${t}_p.rts; bin/rtshoot-$b regrid $s $f --M=$k ;;
    esac
    [ $k = 48 ] && w=2
    ./cut.sh $b ${t}_dd $f st/${t}_dd.rts --prec=d --weak=$((110 * w)) --iter=12 --cut=$S $x
    ./cut.sh $b ${t}_qd st/${t}_dd.rts st/${t}_qd.rts --prec=q --chord=1e-20 --weak=$((80 * w)) --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=$L $X --dirs=log/dirs_$t.csv
done
