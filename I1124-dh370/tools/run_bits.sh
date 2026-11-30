#!/bin/bash
# #1124: bits_check.py run on dh370. run_bits.sh NAME SITE OUTDIR THREADS WHAT CONTROL(0|1) STATE [STATE ...] [--ks=N]
# nice 10, HP_HORIZON_RELAXED=1, waits for 18 GB available, kills the run under 4 GB. Writes OUTDIR/NAME.{jsonl,log,time,load.log,env}.
set -u
NAME=$1 SITE=$2 OUT=$3 THR=$4 WHAT=$5 CTL=$6; shift 6
R=$HOME/Source/i1124
PY=$HOME/Source/i1122/venv/bin/python
mkdir -p $OUT
avail() { awk '/^MemAvailable/{print int($2/1048576)}' /proc/meminfo; }
while [ "$(avail)" -lt 18 ]; do sleep 30; done
{ date -u '+start %F %T UTC'; echo "site $SITE"; readlink -f $SITE/hpkernel/*.so 2>/dev/null | head -1
  git -C $R/code rev-parse HEAD; echo "nproc $(nproc) load $(cut -d' ' -f1-3 /proc/loadavg) avail $(avail) GB"
  echo "threads $THR what $WHAT control $CTL states $*"; ps -eo pid,ni,pcpu,rss,args --sort=-pcpu | head -7 | cut -c1-150; } > $OUT/$NAME.env
cd $R/code/hp || exit 1
CTLARG=""; [ "$CTL" = 1 ] && CTLARG="--control"
env HP_HORIZON_RELAXED=1 PYTHONPATH=$SITE /usr/bin/time -v -o $OUT/$NAME.time nice -n 10 $PY $R/tools/bits_check.py run $OUT/$NAME.jsonl "$@" --threads=$THR --what=$WHAT $CTLARG > $OUT/$NAME.log 2>&1 &
PID=$!
while kill -0 $PID 2>/dev/null; do
  a=$(avail)
  echo "$(date -u +%T) $(cut -d' ' -f1-3 /proc/loadavg) avail_GB $a" >> $OUT/$NAME.load.log
  if [ "$a" -lt 4 ]; then echo "available memory $a GB, stopping" >> $OUT/$NAME.log; kill $PID; fi
  for i in $(seq 30); do kill -0 $PID 2>/dev/null || break; sleep 1; done
done
wait $PID; echo "exit $?" >> $OUT/$NAME.log
date -u '+end %F %T UTC' >> $OUT/$NAME.env
echo "load at end $(cut -d' ' -f1-3 /proc/loadavg)" >> $OUT/$NAME.env
