#!/bin/sh
# usage: run.sh NAME script args...  -> out-1128m/NAME.stdout, exit code on its last line
O=/Users/nathan/Source/out-1128m
name=$1; shift
cd /Users/nathan/Source/choptuik-1128m || exit 1
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 19 /Users/nathan/Source/venv-1128m/bin/python -B "$@" > $O/$name.stdout 2>&1
code=$?
echo "exit=$code" >> $O/$name.stdout
exit $code
