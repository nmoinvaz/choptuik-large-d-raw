#!/bin/bash
# usage: walk6.sh D D ...   one walk per D from the chain states of st/p5_points.jsonl; 8 threads, nice 10; stops at a refused start or a point that does not count
cd /home/nathan/Source/out-1326s5low/log || exit 2
export PYTHONPATH=/home/nathan/Source/md-107a-site RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8
ulimit -v 28000000
for D in "$@"; do
  avail=$(awk '/MemAvailable/ {print int($2 / 1048576)}' /proc/meminfo)
  echo "$(date -u '+%F %H:%M') UTC D $D: $avail GB available" >> walk6.log
  if [ "$avail" -lt 30 ]; then echo "D $D not started: below 30 GB available" >> walk6.log; exit 3; fi
  states=$(jq -r '"st/" + .state' st/p5_points.jsonl | paste -sd,)
  /usr/bin/time -v nice -n 10 timeout ${T:-21600} /home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-1326log/solver/inner_conv/log_chain.py walk st/p5 "$D" "$states" --fine --fill=1.2 --harm=14.5 --show > "chain_$D.log" 2>&1
  rc=$?
  echo "$(date -u '+%F %H:%M') UTC D $D walk exit $rc, peak $(grep 'Maximum resident' "chain_$D.log" | awk '{printf "%.1f GB", $6 / 1048576}')" >> walk6.log
  [ $rc -eq 0 ] || exit 4
  /home/nathan/Source/venv-1326n/bin/python check_point.py "$D" >> walk6.log || exit 5
done
echo "$(date -u '+%F %H:%M') UTC all points count" >> walk6.log
