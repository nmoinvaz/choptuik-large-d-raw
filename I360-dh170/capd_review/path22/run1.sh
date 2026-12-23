#!/bin/bash
# usage: run1.sh <job>
K=/home/nathan/Source/out-360rv/raw/I360-mac-capd/kit/box_1e-28
D=/home/nathan/Source/choptuik-360rv/solver/proof/review_360
O=/home/nathan/Source/out-360rv/path22
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
j=$1
case $j in
  center) x="" ;;
  mut_eq) x="--legs=1 --mutate=eq" ;;
  mut_start) x="--legs=1 --mutate=start" ;;
  col*_p) k=${j:3:1}; x="--cols=$K/c1.txt --col=$k --sign=1 --h=1e-22" ;;
  col*_m) k=${j:3:1}; x="--cols=$K/c1.txt --col=$k --sign=-1 --h=1e-22" ;;
esac
nice -n 10 /home/nathan/Source/venv-m937/bin/python $D/capd_path_taylor.py run $K/point.txt $K/path.txt $O/$j.json $x > $O/$j.log 2>&1
echo "$j exit $?" >> $O/done.txt
