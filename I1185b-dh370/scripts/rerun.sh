#!/bin/bash
# rerun.sh RUNDIR RUNTREE NAME...: each NAME's spec line of RUNDIR/specs.txt under the audit in RUNTREE, results over NAME.* in RUNDIR
OUT=$1; RT=$2; shift 2
RAW=/home/nathan/Source/choptuik-large-d-raw
PY=/home/nathan/Source/venv-1169/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
for NAME in "$@"; do
  IFS='|' read -r n cwd to script args < <(grep "^$NAME|" $OUT/specs.txt) || exit 2
  args=$(echo "$args" | sed "s|@OUT@|$OUT|g; s|@RAW@|$RAW|g")
  cd $RT/$cwd || exit 9
  t0=$(date +%s)
  timeout $to nice -n 10 $PY $RT/solver/proof/float64_audit.py --log=$OUT/$NAME.log --json=$OUT/$NAME.json $RT/$script $args > $OUT/$NAME.out 2> $OUT/$NAME.err
  rc=$?
  echo $rc > $OUT/$NAME.exit
  echo "$(( $(date +%s) - t0 ))" > $OUT/$NAME.time
  echo "$(date -u +%H:%M:%S) $NAME exit $rc after $(( $(date +%s) - t0 )) s" >> $OUT/rerun_log.txt
done
