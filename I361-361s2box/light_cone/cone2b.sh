#!/bin/bash
C=$HOME/Source/choptuik-361s2skip/solver/inner_conv; O=$HOME/Source/out-361s2box/cone; T=$HOME/Source/out-361s2box/tau; cd $C; P=$HOME/Source/venv-1326n/bin/python; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
B="--box=s2,0,1/10000,$T/f300/poly.json,$T/j300/join.log"; B1="--box=1,0,1/2000,$O/box1p.poly.json,$T/j300/join.log"
r() { t=$1; shift; timeout 900 nice -n 5 /usr/bin/time -v $P cone_range.py "$@" > $O/$t.log 2>&1; echo "$t rc $? $(date -u +%T)" >> $O/rcb; }
: > $O/rcb
r planted planted $B --at=1/10000 --rho=1/36 & r planted6 planted $B --at=1/10000 --rscale=1e6 --rho=1/36 & r nochange6 planted $B --at=1/10000 --rscale=1e6 --mutate=nochange --rho=1/36 &
r wrongbox run --sub=2 --procs=2 --noreach --defect=1 --csv=$O/wb.csv --mutate=wrongbox --rho=1/36 $B1 $B & wait; echo "coneb end" >> $O/rcb
