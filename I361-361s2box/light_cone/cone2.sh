#!/bin/bash
# light-cone condition of the second solution over [0, 1/10000], and its planted faults
C=$HOME/Source/choptuik-361s2skip/solver/inner_conv; O=$HOME/Source/out-361s2box/cone; T=$HOME/Source/out-361s2box/tau; mkdir -p $O; cd $C; P=$HOME/Source/venv-1326n/bin/python; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
B="--box=s2,0,1/10000,$T/f300/poly.json,$T/j300/join.log"
r() { t=$1; shift; timeout 1500 nice -n 5 /usr/bin/time -v $P cone_range.py run $B --sub=8 --procs=2 --csv=$O/$t.csv "$@" > $O/$t.log 2>&1; echo "$t rc $? $(date -u +%T)" >> $O/rc; }
: > $O/rc; r base & r cone --mutate=cone & r nochange --mutate=nochange & r dropsub --mutate=dropsub & r wrongbox --mutate=wrongbox & wait; echo "cone end" >> $O/rc
