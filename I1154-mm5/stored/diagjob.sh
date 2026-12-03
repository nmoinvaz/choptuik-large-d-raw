#!/bin/bash
# usage: diagjob.sh NAME ARGS... : path_diag.py ARGS at nice 10 with a 2 h wall cap; log NAME.log in the output folder
{
O=/Users/nathan/Source/choptuik-large-d-raw/I1154-mm5/stored
cd /Users/nathan/Source/choptuik-i1154/hp/trackb2 || exit 1
name=$1; shift
{ date -u '+%Y-%m-%d %H:%M start'; echo "path_diag.py at $(git rev-parse --short HEAD): $*"
  nice -n 10 timeout 7200 /Users/nathan/venv-314/bin/python -u path_diag.py "$@"; echo "exit $?"
  date -u '+%Y-%m-%d %H:%M end'; } > "$O/$name.log" 2>&1
exit
}
