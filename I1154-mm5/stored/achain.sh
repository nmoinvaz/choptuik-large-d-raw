#!/bin/bash
# PLAN_XI.md amendment 5 (a): half loops about s at D 4000 and 2000 (half radius once if inconclusive), the readings
# along the xi1 0.10 path, then (b) at D 4000; nice 10, one process at a time
{
R=/Users/nathan/Source/choptuik-large-d-raw/I1154-mm5
O=$R/sheet
ST=$R/stored
PY=/Users/nathan/venv-314/bin/python
mkdir -p $O $R/nested
cd /Users/nathan/Source/choptuik-i1154/hp/trackb2 || exit 1
H=$(git rev-parse --short HEAD)
loops() {  # D start ra s rho rho2
  for rho in $5 $6; do
    f=$O/loop_D$1_r$rho
    { date -u '+%Y-%m-%d %H:%M start'; echo "loop_mono.py at $H: --start=$ST/$2 --ra=$3 --s=$4 --rho=$rho --half=1 --nseg=96"
      nice -n 10 timeout 3600 $PY -u loop_mono.py --start=$ST/$2 --ra=$3 --s=$4 --rho=$rho --half=1 --nseg=96 --out=$f.json
      echo "exit $?"; $PY loop_mono.py --judge $f.json; date -u '+%Y-%m-%d %H:%M end'; } > $f.log 2>&1
    grep -qE "; (branch point|no monodromy)" $f.log && break
  done
}
loops 4000 start_M8_D4000.json 10.2 6.7939,9.1014 0.15 0.075
loops 2000 start_M8_D2000.json 7.2 4.752,6.466 0.107 0.054
for D in 1000 2000 4000; do
  f=$O/path010_D$D
  { date -u '+%Y-%m-%d %H:%M start'; echo "path_diag.py at $H: --start=$ST/start_M8_D$D.json --xi1=0.10 --tp=1 --locate=40"
    nice -n 10 timeout 3600 $PY -u path_diag.py --start=$ST/start_M8_D$D.json --xi1=0.10 --tp=1 --locate=40
    echo "exit $?"; date -u '+%Y-%m-%d %H:%M end'; } > $f.log 2>&1
done
f=$R/nested/b2n_D4000
{ date -u '+%Y-%m-%d %H:%M start'; echo "b2_newton.py at $H: --start=$ST/start_M8_D4000.json --xi1=0.10 --levels=4 --maxeval=300 --cap=28800"
  nice -n 10 timeout 39600 $PY -u b2_newton.py --start=$ST/start_M8_D4000.json --xi1=0.10 --levels=4 --maxeval=300 --cap=28800 --out=$f.json
  echo "exit $?"; date -u '+%Y-%m-%d %H:%M end'; } > $f.log 2>&1
exit
}
