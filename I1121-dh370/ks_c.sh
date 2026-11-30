#!/bin/bash
# #1121 (c), t5's order: D 100000's gated start (jump_ks100600_ph.npz) at ks 100600, 4 threads, one residual each by the tiled
# kernel (A: #1122's variant A, site_A, read only) and the NTT kernel (N: site_N), one at a time, A first. Both builds have
# relaxed inlining. Stops the unit if available memory falls under 4 GB. Output: raw/I1121-dh370/d100k_c/.
set -u
R=$HOME/Source/i1121
OUT=$R/raw/I1121-dh370/d100k_c
ST=$OUT/status
PY=$HOME/Source/i1122/venv/bin/python
STATE=$R/state/jump_ks100600_ph.npz
SA=$HOME/Source/i1122/site_A
KS=100600
mkdir -p $OUT
log() { echo "$(date -u '+%F %T') $*" >> $ST; }
avail() { awk '/^MemAvailable/{print int($2/1048576)}' /proc/meminfo; }
gate() { while [ "$(avail)" -lt 18 ]; do sleep 60; done; }
( while true; do
    a=$(avail)
    echo "$(date -u +%T) $(cut -d' ' -f1-3 /proc/loadavg) avail_GB $a $(ps -eo pcpu,comm --sort=-pcpu --no-headers | head -6 | tr -s ' ' | tr '\n' ';')" >> $OUT/load.log
    if [ "$a" -lt 4 ]; then log "available memory $a GB, stopping"; systemctl --user stop i1124-ntt-run.service; fi
    sleep 60
  done ) &
SAMPLER=$!
trap 'kill $SAMPLER 2>/dev/null' EXIT
cd $R/hp_C/hp || exit 1
run() {  # run <name> <site>
  local name=$1 site=$2
  gate
  log "$name ks $KS start load $(cut -d' ' -f1-3 /proc/loadavg) avail $(avail) GB"
  env HP_HORIZON_RELAXED=1 PYTHONPATH=$site /usr/bin/time -v -o $OUT/$name.ks$KS.time nice -n 19 $PY $R/tools/ks_resid.py $STATE $KS --threads=4 --parts=8 --out=$OUT/$name > $OUT/$name.ks$KS.log 2>&1
  log "$name ks $KS exit $? load $(cut -d' ' -f1-3 /proc/loadavg)"
}
run A $SA
run C $R/site_C
{ echo "== compare tiled (A) vs scratch NTT (C) at ks $KS"; $PY $R/tools/compare.py $OUT/A_ks$KS.npz $OUT/C_ks$KS.npz; } 2>&1 | tee -a $OUT/compare.log >> $ST
touch $OUT/DONE
log done
