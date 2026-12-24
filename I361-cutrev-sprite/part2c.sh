#!/bin/bash
# part2c.sh: case (c), finite D = 1000, before and after
O=~/out361cutrev; NEW=~/w361cutrev/solver/inner_conv; OLD=$O/old
run() { n=$1; d=$2; shift; shift
  ( cd $d; ulimit -v 3500000; nice -n 10 ~/venv/bin/python nk_point.py "$@" > $O/p2/$n.log 2>&1; echo "exit $?" >> $O/p2/$n.log ) ; }
C="--Jc=44 --Mc=3 --dN=10 --d1=6 --dm=6 --dL=30 --rho=41/1024 --goal=1e-14"
for v in old new; do d=$OLD; [ $v = new ] && d=$NEW
  run c_$v $d $O/in/D1000m3_3_70_1000.npz 1000 24 3 $C --M2=15 &
  run c21_$v $d $O/in/D1000m3_3_70_1000.npz 1000 24 3 $C --M2=21
  wait
done
