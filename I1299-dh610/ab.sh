#!/bin/bash
# #1299: A/B of glibc's page size on ab_res.py. A: default malloc. B: GLIBC_TUNABLES=glibc.malloc.hugetlb=1.
#   ab.sh OUT TAG STATE KS ORDER        (ORDER e.g. ABBA; runs are numbered in order)
# Each run: /usr/bin/time -v, pinned to CPUs 0,2,4,6,8 (5 P-cores), nice 10, 30-min cap; a sampler logs the python
# process's AnonHugePages and Rss from /proc every 2 s.
set -u
OUT=$1; TAG=$2; STATE=$3; KS=$4; ORDER=$5
HP=$HOME/Source/t5-1299/hp; PY=$HOME/Source/venv-1294/bin/python
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
cd "$HP" || exit 2
n=0
for arm in $(echo "$ORDER" | grep -o .); do
  n=$((n + 1)); log="$OUT/${TAG}_${n}${arm}.log"; smp="$OUT/${TAG}_${n}${arm}.mem"
  if [ "$arm" = B ]; then tun=glibc.malloc.hugetlb=1; else tun=; fi
  echo "$(date -u '+%F %T') start ${n}${arm} load $(cut -d' ' -f1-3 /proc/loadavg)" >> "$OUT/${TAG}_order.log"
  if [ -n "$tun" ]; then
    env GLIBC_TUNABLES=$tun /usr/bin/time -v timeout 1800 taskset -c 0,2,4,6,8 nice -n 10 \
      "$PY" -u "$OUT/ab_res.py" "$STATE" --ks "$KS" --threads 5 > "$log" 2>&1 &
  else
    env -u GLIBC_TUNABLES /usr/bin/time -v timeout 1800 taskset -c 0,2,4,6,8 nice -n 10 \
      "$PY" -u "$OUT/ab_res.py" "$STATE" --ks "$KS" --threads 5 > "$log" 2>&1 &
  fi
  tp=$!
  pp=""
  while kill -0 $tp 2>/dev/null; do
    pp=$(pgrep -n -f "ab_res.py $STATE")  # newest: the python that timeout started
    if [ -n "$pp" ] && [ -r /proc/$pp/smaps_rollup ]; then
      echo "$(date -u '+%T') $(grep -E '^(Rss|AnonHugePages):' /proc/$pp/smaps_rollup | tr -s ' ' | tr '\n' ' ')" >> "$smp"
    fi
    sleep 2
  done
  wait $tp; echo "$(date -u '+%F %T') end ${n}${arm} rc $?" >> "$OUT/${TAG}_order.log"
done
