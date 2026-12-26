#!/bin/sh
O=/Users/nathan/Source/out-89ptsrev
cd /Users/nathan/Source/choptuik-89ptsrev/solver/inner_conv || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PY=/Users/nathan/Source/venv-1274/bin/python
mut() {
  [ -f $O/mut/stop ] && exit 0
  caffeinate -is /usr/bin/time -l -o $O/mut/$1.time nice -n 12 $PY -I -u $O/mut/snapshot.py check $O/raw_in/points/center/d175.json $O/raw_in/pt175.log 175 76 31 141 --dump=$O/nkp/d175_cols.npz --mutate=$1 > $O/mut/$1.log 2>&1
  echo $? > $O/mut/$1.rc
}
est() {
  name=$1; center=$2; shift 2
  [ -f $O/est/stop ] && exit 0
  caffeinate -is /usr/bin/time -l -o $O/est/$name.time nice -n 12 $PY -I -u $O/est/snapshot.py estimate $O/raw_in/points/center/$center.json 31 "$@" --csv=data/review_points_89_estimate.csv > $O/est/$name.log 2>&1
  echo $? > $O/est/$name.rc
}
mut drop_column
mut no_euZ2
mut no_Ae
mut shift
est from150 d150 175:76 140:84 140:100 130:84 130:100 130:116
est from175 d175 150:84
echo done > $O/est/done
