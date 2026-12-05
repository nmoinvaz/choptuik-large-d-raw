#!/bin/bash
# run_one.sh OUTDIR RUNTREE AUDIT NAME: one line of specs.txt under the audit, with a timeout; writes NAME.log/.json/.out/.err/.exit/.time
OUT=$1; RT=$2; AUDIT=$3; NAME=$4
[ -e $OUT/$NAME.lock ] && exit 0
touch $OUT/$NAME.lock
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
export PYTHONUTF8=1
PY=/c/Users/nathan/Source/venv-i1169/Scripts/python.exe
IFS='|' read -r n cwd to script args < <(grep "^$NAME|" $OUT/specs.txt)
OUTW=$(cygpath -m $OUT); RAWW=D:/choptuik-i1175-raw; args=$(echo "$args" | sed "s|@OUT@|$OUTW|g; s|@RAW@|$RAWW|g")
cd $RT/$cwd || exit 9
t0=$(date +%s)
timeout $to $PY -X utf8 $AUDIT --log=$OUTW/$NAME.log --json=$OUTW/$NAME.json $RT/$script $args > $OUT/$NAME.out 2> $OUT/$NAME.err
rc=$?
echo $rc > $OUT/$NAME.exit
echo "$(( $(date +%s) - t0 ))" > $OUT/$NAME.time
echo "$(date -u +%H:%M:%S) $NAME exit $rc after $(( $(date +%s) - t0 )) s" >> $OUT/runs.txt
