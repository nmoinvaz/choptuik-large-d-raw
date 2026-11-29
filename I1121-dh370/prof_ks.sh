#!/bin/bash
# #1121 (b): the NTT kernel (N) with a stack sample of every thread every few seconds (eu-stack, which stops the process for about
# 0.25 s a sample), D 50000 at ks 51000 and D 100000's start at ks 100600, 4 threads, one at a time. Waits for ks_d100k.sh's DONE
# first, so the timed runs are not touched. Output: raw/I1121-dh370/prof2/.
set -u
R=$HOME/Source/i1121
OUT=$R/raw/I1121-dh370/prof2
PY=$HOME/Source/i1122/venv/bin/python
ST=$OUT/status
mkdir -p $OUT
log() { echo "$(date -u '+%F %T') $*" >> $ST; }
avail() { awk '/^MemAvailable/{print int($2/1048576)}' /proc/meminfo; }
until [ -e $R/raw/I1121-dh370/d100k/DONE ]; do sleep 30; done
( while true; do
    a=$(avail)
    echo "$(date -u +%T) $(cut -d' ' -f1-3 /proc/loadavg) avail_GB $a $(ps -eo pcpu,comm --sort=-pcpu --no-headers | head -6 | tr -s ' ' | tr '\n' ';')" >> $OUT/load.log
    if [ "$a" -lt 4 ]; then log "available memory $a GB, stopping"; systemctl --user stop i1121-prof2.service; fi
    sleep 60
  done ) &
SAMPLER=$!
trap 'kill $SAMPLER 2>/dev/null' EXIT
cd $R/hp_N/hp || exit 1
run() {  # run <tag> <state> <ks> <interval>
  local tag=$1 state=$2 ks=$3 iv=$4
  while [ "$(avail)" -lt 18 ]; do sleep 60; done
  log "$tag ks $ks start load $(cut -d' ' -f1-3 /proc/loadavg) avail $(avail) GB"
  env HP_HORIZON_RELAXED=1 PYTHONPATH=$R/site_N /usr/bin/time -v -o $OUT/$tag.ks$ks.time nice -n 19 $PY $R/tools/ks_resid.py $state $ks --threads=4 --parts=8 --out=$OUT/$tag > $OUT/$tag.ks$ks.log 2>&1 &
  local tp=$!
  local pid="" n=0
  while [ -z "$pid" ] && [ $n -lt 12 ]; do sleep 5; pid=$(pgrep -f "^$PY .*ks_resid.py $state $ks" | head -1); n=$((n + 1)); done
  sleep 20
  log "$tag python pid $pid"
  bash $R/tools/stack_sampler.sh "$pid" $OUT/$tag.ks$ks.stacks $iv
  wait $tp
  log "$tag ks $ks exit $? load $(cut -d' ' -f1-3 /proc/loadavg)"
  gzip -f $OUT/$tag.ks$ks.stacks
}
run N50 $R/state/start_kc260.npz 51000 10
run N100 $R/state/jump_ks100600_ph.npz 100600 15
touch $OUT/DONE
log done
