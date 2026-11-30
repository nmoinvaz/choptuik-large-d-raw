#!/bin/bash
# #1124: one residual run on dh370. run_resid.sh NAME SITE STATE KS THREADS OUTDIR [ENV=VAL ...]
# nice 10, HP_HORIZON_RELAXED=1, 8 parts, waits for 18 GB available. Writes OUTDIR/NAME.{log,time,load.log,tl.tsv,env}. Stops the unit
# (UNIT env) if available memory falls under 4 GB. The per-thread timeline is read from /proc once a second.
set -u
NAME=$1 SITE=$2 STATE=$3 KS=$4 THR=$5 OUT=$6; shift 6
R=$HOME/Source/i1124
PY=$HOME/Source/i1122/venv/bin/python
mkdir -p $OUT
avail() { awk '/^MemAvailable/{print int($2/1048576)}' /proc/meminfo; }
while [ "$(avail)" -lt 18 ]; do sleep 30; done
{ date -u '+start %F %T UTC'; echo "site $SITE"; readlink -f $SITE/hpkernel/*.so 2>/dev/null | head -1
  git -C $R/code rev-parse HEAD; echo "nproc $(nproc) load $(cut -d' ' -f1-3 /proc/loadavg) avail $(avail) GB"
  echo "env: HP_HORIZON_RELAXED=1 $*"; ps -eo pid,ni,pcpu,rss,args --sort=-pcpu | head -7 | cut -c1-150; } > $OUT/$NAME.env
cd ${HPDIR:-$R/code/hp} || exit 1
env HP_HORIZON_RELAXED=1 PYTHONPATH=$SITE "$@" /usr/bin/time -v -o $OUT/$NAME.time nice -n 10 $PY $R/tools/resid_run.py $STATE $KS --threads=$THR --out=$OUT/$NAME > $OUT/$NAME.log 2>&1 &
PID=$!
# $PID is /usr/bin/time; the python process is its child
for i in $(seq 30); do PP=$(pgrep -P $PID | head -1); [ -n "$PP" ] && break; sleep 1; done
$PY $R/tools/tl_sampler.py ${PP:-$PID} $OUT/$NAME.tl.tsv 1.0 &
SAMP=$!
while kill -0 $PID 2>/dev/null; do
  a=$(avail)
  echo "$(date -u +%T) $(cut -d' ' -f1-3 /proc/loadavg) avail_GB $a $(ps -eo pcpu,comm --sort=-pcpu --no-headers | head -6 | tr -s ' ' | tr '\n' ';')" >> $OUT/$NAME.load.log
  if [ "$a" -lt 4 ]; then echo "available memory $a GB, stopping" >> $OUT/$NAME.log; kill $PID; fi
  for i in $(seq 60); do kill -0 $PID 2>/dev/null || break; sleep 1; done
done
wait $PID; echo "exit $?" >> $OUT/$NAME.log
wait $SAMP
date -u '+end %F %T UTC' >> $OUT/$NAME.env
echo "load at end $(cut -d' ' -f1-3 /proc/loadavg)" >> $OUT/$NAME.env
