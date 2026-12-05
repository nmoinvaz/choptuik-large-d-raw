#!/bin/bash
# plain_compare.sh OUTDIR RUNTREE NAME: the run NAME again without the audit (same tree, same arguments): its exit code and stdout against the audited run's
OUT=$1; RT=$2; NAME=$3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
PY=/c/Users/nathan/Source/venv-i1169/Scripts/python.exe
IFS='|' read -r n cwd to script args < <(grep "^$NAME|" $OUT/specs.txt)
OUTW=$(cygpath -m $OUT); RAWW=D:/choptuik-i1175-raw; args=$(echo "$args" | sed "s|@OUT@/|$OUTW/plain_|g; s|@RAW@|$RAWW|g")
cd $RT/$cwd || exit 9
timeout $to $PY -X utf8 $RT/$script $args > $OUT/$NAME.plain.out 2> $OUT/$NAME.plain.err
rc=$?
a=$(cat $OUT/$NAME.exit)
if cmp -s $OUT/$NAME.plain.out $OUT/$NAME.out; then same=identical; else same="DIFFERENT ($(diff $OUT/$NAME.plain.out $OUT/$NAME.out | grep -c '^[<>]') lines)"; fi
echo "$NAME plain exit $rc, audited exit $a, stdout $same" >> $OUT/plain_compare.txt
