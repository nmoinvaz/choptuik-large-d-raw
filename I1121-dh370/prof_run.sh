#!/bin/bash
# the NTT kernel with mullow timing (multidouble 7004b97 on ac7628d): D 50000 residual at ks 51000, 4 threads; the MDPROF
# lines of stderr give the time in mullow by the larger factor and the route
R=$HOME/Source/i1121
OUT=$R/raw/I1121-dh370/prof
mkdir -p $OUT
bash $R/build_p.sh
[ "$(cat $R/raw/I1121-dh370/build_P/exit.txt)" = "exit 0" ] || exit 1
( while true; do echo "$(date -u +%T) $(cut -d" " -f1-3 /proc/loadavg) $(ps -eo pcpu,comm --sort=-pcpu --no-headers | head -6 | tr -s " " | tr "\n" ";")"; sleep 60; done >> $OUT/load.log ) &
SAMPLER=$!
trap "kill $SAMPLER 2>/dev/null" EXIT
cd $R/hp_P/hp
echo "$(date -u "+%F %T") P ks 51000 start load $(cut -d" " -f1-3 /proc/loadavg)" >> $OUT/status
env HP_HORIZON_RELAXED=1 PYTHONPATH=$R/site_P /usr/bin/time -v -o $OUT/P.ks51000.time nice -n 19 $HOME/Source/i1122/venv/bin/python $R/tools/ks_resid.py $R/state/start_kc260.npz 51000 --threads=4 --parts=8 --out=$OUT/P > $OUT/P.ks51000.log 2>&1
echo "$(date -u "+%F %T") P ks 51000 exit $?" >> $OUT/status
touch $OUT/DONE
