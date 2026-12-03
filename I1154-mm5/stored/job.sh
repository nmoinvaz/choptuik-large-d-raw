#!/bin/bash
# usage: mm5_job.sh NAME ARGS... : b2_newton.py ARGS at nice 10 with a 6 h wall cap; log NAME.log in the output folder
{
O=/Users/nathan/Source/choptuik-large-d-raw/I1154-mm5/stored
cd /Users/nathan/Source/choptuik-i1154/hp/trackb2 || exit 1
name=$1; shift
{ date -u '+%Y-%m-%d %H:%M start'; echo "b2_newton.py at $(git rev-parse --short HEAD): $*"
  nice -n 10 timeout 21600 /Users/nathan/venv-314/bin/python -u b2_newton.py "$@"; echo "exit $?"
  date -u '+%Y-%m-%d %H:%M end'; } > "$O/$name.log" 2>&1
exit
}
