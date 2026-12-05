#!/bin/bash
# run_prod.sh OUTDIR RUNTREE NAME: the line NAME of OUTDIR/specs.txt under float64_audit.py, as run_one.sh does on Windows; writes
# NAME.{log,json,out,err,exit,time}. @RAW@ is the sparse raw-data checkout, @OUT@ the run dir.
OUT=$1; RT=$2; NAME=$3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
PY=~/Source/venv-1169/bin/python
IFS='|' read -r n cwd to script args < <(grep "^$NAME|" $OUT/specs.txt)
args=$(echo "$args" | sed "s|@OUT@|$OUT|g; s|@RAW@|$HOME/Source/rawpush.old300|g")
cd $RT/$cwd || exit 9
t0=$(date +%s)
timeout $to nice -n 10 $PY -X utf8 $RT/solver/proof/float64_audit.py --log=$OUT/$NAME.log --json=$OUT/$NAME.json $RT/$script $args > $OUT/$NAME.out 2> $OUT/$NAME.err
rc=$?
echo $rc > $OUT/$NAME.exit
echo "$(( $(date +%s) - t0 ))" > $OUT/$NAME.time
echo "$(date -u +%H:%M:%S) $NAME exit $rc after $(( $(date +%s) - t0 )) s" >> $OUT/runs.txt
