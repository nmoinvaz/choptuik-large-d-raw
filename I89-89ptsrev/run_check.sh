#!/bin/sh
O=/Users/nathan/Source/out-89ptsrev
cd /Users/nathan/Source/choptuik-89ptsrev/solver/inner_conv || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
run() {
  name=$1; shift
  [ -f $O/check/stop ] && exit 0
  caffeinate -is /usr/bin/time -l -o $O/check/$name.time nice -n 12 /Users/nathan/Source/venv-1274/bin/python -I -u $O/check/snapshot.py check "$@" > $O/check/$name.log 2>&1
  echo $? > $O/check/$name.rc
}
run d175 $O/raw_in/points/center/d175.json $O/raw_in/pt175.log 175 76 31 141 --dump=$O/nkp/d175_cols.npz --csv=data/review_points_89.csv
run d150 $O/raw_in/points/center/d150.json $O/raw_in/pt150.log 150 84 31 171 --csv=data/review_points_89.csv
echo done > $O/check/done
