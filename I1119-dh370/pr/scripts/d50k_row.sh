#!/bin/bash
# hp PR, the long-pair row where the NTT runs: D 50000's relaxed residual at ks 27918 (#1121's state and options),
# by this PR's build (5.3.0, native, site_pr), against #1121's stored tiled (A) and NTT (N) residuals of the same state.
# The D 20000 row ran no NTT (raw/long/probe), so it could not fail on the kernel switch; this one must differ from A
# (93 of 577 entries in #1121) and must equal N.
set -u
R=$HOME/Source/i1119
OUT=$R/raw/d50k
ST=$OUT/status
PY=$HOME/Source/i1122/venv/bin/python
STATE=$HOME/Source/i1121/state/start_kc260.npz
RUNS=$HOME/Source/i1121/raw/I1121-dh370/runs
KS=27918
mkdir -p $OUT
log() { echo "$(date -u '+%F %T') $*" >> $ST; }
avail() { awk '/^MemAvailable/{print int($2/1048576)}' /proc/meminfo; }
( while true; do echo "$(date -u +%T) $(cut -d' ' -f1-3 /proc/loadavg) avail_GB $(avail)" >> $OUT/load.log; sleep 60; done ) &
SAMPLER=$!
trap 'kill $SAMPLER 2>/dev/null' EXIT
cd $R/hp_pr/hp || exit 1
while [ "$(avail)" -lt 12 ]; do sleep 60; done
log "new ks $KS start load $(cut -d' ' -f1-3 /proc/loadavg) avail $(avail) GB"
env HP_HORIZON_RELAXED=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$R/site_pr /usr/bin/time -v -o $OUT/new.ks$KS.time \
  nice -n 10 $PY $R/long/ks_resid.py $STATE $KS --threads=4 --parts=8 --out=$OUT/new > $OUT/new.ks$KS.log 2>&1
log "new ks $KS exit $? load $(cut -d' ' -f1-3 /proc/loadavg)"
{
  echo "== new (5.3.0, native) against #1121's tiled A at ks $KS"
  $PY $R/long/compare.py $RUNS/A_ks$KS.npz $OUT/new_ks$KS.npz
  echo "== new (5.3.0, native) against #1121's NTT N at ks $KS"
  $PY $R/long/compare.py $RUNS/N_ks$KS.npz $OUT/new_ks$KS.npz
  echo "== control: #1121's N against its A (the stored pair)"
  $PY $R/long/compare.py $RUNS/A_ks$KS.npz $RUNS/N_ks$KS.npz
} 2>&1 | tee -a $OUT/compare.log >> $ST
touch $OUT/DONE
log done
