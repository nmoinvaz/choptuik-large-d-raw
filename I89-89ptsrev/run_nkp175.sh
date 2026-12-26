#!/bin/sh
O=/Users/nathan/Source/out-89ptsrev
cd /Users/nathan/Source/choptuik-89ptsrev/solver/inner_conv || exit 9
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 caffeinate -is /usr/bin/time -l nice -n 12 /Users/nathan/Source/venv-1274/bin/python -I -u review_points_89.py dump $O/nkp/d175_cols.npz $O/raw_in/points/center/d175.json 175 76 31 --M2=141 --d1=28 --Jc=130 --Mc=71 --rho=41/1024 --goal=1e-27 --save=$O/nkp/d175.json > $O/nkp/d175.log 2> $O/nkp/d175.time
echo $? > $O/nkp/d175.rc
