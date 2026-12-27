#!/bin/bash
# usage: walk6c.sh D   restart of walk6.sh for one D that is also given the states that D already has; env T seconds (default 36000), TRIES (default 4), FILL (default 1.3)
cd /home/nathan/Source/out-1326s5low/log || exit 2
export PYTHONPATH=/home/nathan/Source/md-107a-site RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8
ulimit -v 28000000
D=$1
avail=$(awk '/MemAvailable/ {print int($2 / 1048576)}' /proc/meminfo)
echo "$(date -u '+%F %H:%M') UTC D $D restart: $avail GB available" >> walk6.log
if [ "$avail" -lt 30 ]; then echo "D $D not started: below 30 GB available" >> walk6.log; exit 3; fi
states=$( (jq -r '"st/" + .state' st/p5_points.jsonl; jq -r --arg D "$D" 'select(.D == $D and .ok) | "st/" + .state' st/p5.jsonl | tail -1) | paste -sd,)
echo "states: $states" >> walk6.log
/usr/bin/time -v nice -n 10 timeout ${T:-36000} /home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-1326log/solver/inner_conv/log_chain.py walk st/p5 "$D" "$states" --fine --fill=${FILL:-1.3} --harm=14.5 --tries=${TRIES:-4} --show > "chain_${D}_restart.log" 2>&1
rc=$?
echo "$(date -u '+%F %H:%M') UTC D $D walk exit $rc, peak $(grep 'Maximum resident' "chain_${D}_restart.log" | awk '{printf "%.1f GB", $6 / 1048576}')" >> walk6.log
[ $rc -eq 0 ] || exit 4
/home/nathan/Source/venv-1326n/bin/python check_point.py "$D" >> walk6.log || exit 5
echo "$(date -u '+%F %H:%M') UTC D $D counts" >> walk6.log
