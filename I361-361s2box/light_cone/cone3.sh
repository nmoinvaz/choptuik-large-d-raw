#!/bin/bash
C=$HOME/Source/choptuik-361s2skip/solver/inner_conv; O=$HOME/Source/out-361s2box/cone; T=$HOME/Source/out-361s2box/tau; cd $C; P=$HOME/Source/venv-1326n/bin/python; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
B="--box=s2,0,1/10000,$T/f300/poly.json,$T/j300/join.log"; D="--dP=100 --dL=130"
r() { t=$1; shift; timeout 1200 nice -n 5 /usr/bin/time -v $P review_cone_range_new.py "$@" > $O/$t.log 2>&1; echo "$t rc $? $(date -u +%T)" >> $O/rcd; }
: > $O/rcd
r rbase box $B --sub=8 --only=all --N=80 --L=48 --procs=3 $D --csv=$O/rbase.csv & r rwrong box $B --sub=8 --only=last --only=7 --N=60 --L=40 --procs=1 --noreach $D --mutate=wrongbox --wrong=$O/box1p.poly.json & r rnotail box $B --sub=8 --only=7 --N=60 --L=40 --procs=1 --noreach $D --mutate=notail &
r rfloat float $B --at=1/10000 --rscale=1e6 & r rfloatnc float $B --at=1/10000 --rscale=1e6 --mutate=nochange & wait; echo "coned end" >> $O/rcd
