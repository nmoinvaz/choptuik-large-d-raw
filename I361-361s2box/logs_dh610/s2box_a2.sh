#!/bin/bash
# steps 1 to 3 of I361-361s2box/commands_box10002.md: centers, inverses, polynomial
O=$HOME/Source/out-361s2box; DIR=$O/box10002; mkdir -p $DIR; cd $HOME/Source/choptuik-361s2box/solver/inner_conv || exit 1
P=$HOME/Source/venv-1326n/bin/python; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35"
rc() { echo "$1 rc $2 $(date -u +%T)" >> $O/a.rc; }
git log -1 --format=%h > $O/a.rc; $P nk_box.py nodes 0 1/10000 9 > $O/nodes.txt; rc nodes $?
cen() { [ -s $DIR/c$1.json ] || nice -n 12 $P nk_point.py $O/centre_36_m131.json $2 90 41 $OPT --centre=1 --goal=1e-27 --save=$DIR/c$1.json > $O/c$1.log 2>&1; rc c$1 $?; }
inv() { nice -n 12 $P nk_box.py inverse 0 1/10000 9 $DIR 90 41 $1 $OPT --M2=55 > $O/x$1.log 2>&1; rc x$1 $?; }
n=0; while read k D; do cen $k $D & n=$((n+1)); [ $((n%3)) = 0 ] && wait; done < $O/nodes.txt; wait
[ $(ls $DIR/c?.json | wc -l) = 9 ] || { rc STOP_centers 1; exit 1; }
for k in 0 1 2 3 4 5 6 7 8; do inv $k & [ $((k%2)) = 1 ] && wait; done; wait
[ $(ls $DIR/X?.npy | wc -l) = 9 ] || { rc STOP_inverses 1; exit 1; }
OPENBLAS_NUM_THREADS=2 nice -n 12 $P nk_box.py poly 0 1/10000 9 $DIR 90 41 $OPT > $O/poly.log 2>&1; rc poly $?; echo "s2box_a end" >> $O/a.rc
