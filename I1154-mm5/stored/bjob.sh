#!/bin/bash
# PLAN_XI.md amendment 5 (b): the nested solve at xi1 0.10 from the ladder start, one D; nice 10
{
R=/Users/nathan/Source/choptuik-large-d-raw/I1154-mm5
ST=$R/stored
mkdir -p $R/nested
cd /Users/nathan/Source/choptuik-i1154/hp/trackb2 || exit 1
f=$R/nested/b2n_D$1
{ date -u '+%Y-%m-%d %H:%M start'; echo "b2_newton.py at $(git rev-parse --short HEAD): --start=$ST/start_M8_D$1.json --xi1=0.10 --levels=4 --maxeval=300 --cap=28800"
  nice -n 10 timeout 39600 /Users/nathan/venv-314/bin/python -u b2_newton.py --start=$ST/start_M8_D$1.json --xi1=0.10 --levels=4 --maxeval=300 --cap=28800 --out=$f.json
  echo "exit $?"; date -u '+%Y-%m-%d %H:%M end'; } > $f.log 2>&1
exit
}
