#!/bin/bash
# part2.sh: one small case each of (a) D = inf, no cut, (b) --cut, (c) finite D, with the file before (35f2d8cbf, in ~/out361cutrev/old) and after (the worktree)
O=~/out361cutrev; NEW=~/w361cutrev/solver/inner_conv; OLD=$O/old
run() { n=$1; d=$2; shift; shift
  ( cd $d; ulimit -v 3500000; nice -n 10 ~/venv/bin/python nk_point.py "$@" > $O/p2/$n.log 2>&1; echo "exit $?" >> $O/p2/$n.log ) ; }
for v in old new; do d=$OLD; [ $v = new ] && d=$NEW
  C="--Jc=44 --Mc=9 --dN=10 --d1=6 --dm=6 --dL=10 --rho=41/1024 --goal=1e-14"
  run a_$v $d $O/in/START_M9.npz inf 24 3 $C --M2=21
  run a15_$v $d $O/in/START_M9.npz inf 24 3 $C --M2=15
  run b21_$v $d $O/in/START_M9.npz inf 24 3 $C --cut=9 --M2=21
  run b15_$v $d $O/in/START_M9.npz inf 24 3 $C --cut=9 --M2=15
  run b9_$v $d $O/in/START_M9.npz inf 24 3 $C --cut=9 --M2=9
  run c_$v $d $O/in/D1000_9_70_1000.npz 1000 24 3 $C --M2=15
done
