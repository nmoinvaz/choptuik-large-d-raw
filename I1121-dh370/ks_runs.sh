#!/bin/bash
# #1121 check 3 and 4: D 50000's residual at ks 27918 and 51000 on 4 threads, the NTT kernel (site_N, hp_N) and the tiled
# one (#1122's variant A, site_A, read only). Both built with relaxed inlining (#[inline(always)] -> #[inline]).
set -u
R=$HOME/Source/i1121
OUT=$R/raw/I1121-dh370/runs
ST=$OUT/status
PY=$HOME/Source/i1122/venv/bin/python
STATE=$R/state/start_kc260.npz
SA=$HOME/Source/i1122/site_A
mkdir -p $OUT
log() { echo "$(date -u '+%F %T') $*" >> $ST; }
gate() { while [ "$(free -g | awk '/^Mem:/{print $7}')" -lt 10 ]; do sleep 60; done; }
# one sample of the load and the heaviest processes a minute
( while true; do echo "$(date -u +%T) $(cut -d' ' -f1-3 /proc/loadavg) $(ps -eo pcpu,comm --sort=-pcpu --no-headers | head -6 | tr -s ' ' | tr '\n' ';')"; sleep 60; done >> $OUT/load.log ) &
SAMPLER=$!
trap 'kill $SAMPLER 2>/dev/null' EXIT
cd $R/hp_N/hp || exit 1
run() {  # run <name> <site> <ks>
  local name=$1 site=$2 ks=$3
  gate
  log "$name ks $ks start load $(cut -d' ' -f1-3 /proc/loadavg)"
  env HP_HORIZON_RELAXED=1 PYTHONPATH=$site /usr/bin/time -v -o $OUT/$name.ks$ks.time nice -n 19 $PY $R/tools/ks_resid.py $STATE $ks --threads=4 --parts=8 --out=$OUT/$name > $OUT/$name.ks$ks.log 2>&1
  log "$name ks $ks exit $? load $(cut -d' ' -f1-3 /proc/loadavg)"
}
cmp_() { { echo "== compare tiled (A) vs NTT (N) at ks $1"; $PY $R/tools/compare.py $OUT/A_ks$1.npz $OUT/N_ks$1.npz; } 2>&1 | tee -a $OUT/compare.log >> $ST; }
run N $R/site_N 27918
run A $SA 27918
cmp_ 27918
run N $R/site_N 51000
run A $SA 51000
cmp_ 51000
touch $OUT/DONE
log done
