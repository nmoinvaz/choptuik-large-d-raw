#!/bin/bash
# hp PR long-pair row (t5's order): the octo-double residual of D 20000's tail state (h23, ks 20600) by the tiled kernel (old: multidouble
# 5.2.0's source with inline(always) relaxed, #1122's site_A, read only) and by the NTT kernel (new: this PR's build over crates.io 5.3.0,
# site_pr, native), same Python (the PR's hp/), 4 threads, 8 parts, HP_HORIZON_RELAXED=1, nice 10, old first. Alert-only sampler.
set -u
R=$HOME/Source/i1119
OUT=$R/raw/long
ST=$OUT/status
PY=$HOME/Source/i1122/venv/bin/python
STATE=$R/state/release_ls_h23_D20000.0000.npz
KS=20600
mkdir -p $OUT
log() { echo "$(date -u '+%F %T') $*" >> $ST; }
avail() { awk '/^MemAvailable/{print int($2/1048576)}' /proc/meminfo; }
( while true; do echo "$(date -u +%T) $(cut -d' ' -f1-3 /proc/loadavg) avail_GB $(avail) $(ps -eo pcpu,comm --sort=-pcpu --no-headers | head -5 | tr -s ' ' | tr '\n' ';')" >> $OUT/load.log; sleep 60; done ) &
SAMPLER=$!
trap 'kill $SAMPLER 2>/dev/null' EXIT
cd $R/hp_pr/hp || exit 1
run() {  # run <name> <site>
  local name=$1 site=$2
  while [ "$(avail)" -lt 12 ]; do sleep 60; done
  log "$name ks $KS start load $(cut -d' ' -f1-3 /proc/loadavg) avail $(avail) GB"
  env HP_HORIZON_RELAXED=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$site /usr/bin/time -v -o $OUT/$name.ks$KS.time nice -n 10 $PY $R/long/ks_resid.py $STATE $KS --threads=4 --parts=8 --out=$OUT/$name > $OUT/$name.ks$KS.log 2>&1
  log "$name ks $KS exit $? load $(cut -d' ' -f1-3 /proc/loadavg)"
}
run old $HOME/Source/i1122/site_A
run new $R/site_pr
{ echo "== compare old (tiled) vs new (NTT) at ks $KS"; $PY $R/long/compare.py $OUT/old_ks$KS.npz $OUT/new_ks$KS.npz; } 2>&1 | tee -a $OUT/compare.log >> $ST
touch $OUT/DONE
log done
