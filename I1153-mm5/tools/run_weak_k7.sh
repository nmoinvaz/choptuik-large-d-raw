#!/bin/bash
# order (k7): weak_dir.py --plan asked on states given as NAME=STATE pairs, one after another, hard stop at DEADLINE (epoch s);
# usage: run_weak_k7.sh LANE THREADS DEADLINE NAME=STATE ...; RSS of the lane sampled every 30 s, lane killed above 30 GB (two lanes run side by side)
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
lane=$1; thr=$2; DEADLINE=$3; shift 3
cd $HP_REPO/hp/i1153 || exit 2
for pair in "$@"; do
  n=${pair%%=*}; st=${pair#*=}
  left=$(( DEADLINE - $(date +%s) ))
  [ $left -lt 600 ] && { echo "$(date -u +%T) $n skipped (cap)" >> $R/out/weak/run_k7.log; continue; }
  nice -n 5 timeout $left $HP_REPO/.venv/bin/python -u $R/tools/weak_dir.py $st $R/out/weak/k7_$n.json --w 8 --threads $thr --plan asked > $R/out/weak/k7_$n.log 2>&1 &
  pid=$!
  while kill -0 $pid 2>/dev/null; do
    r=$(ps -o rss= -p $pid 2>/dev/null | awk '{s+=$1} END{printf "%.2f", s/1048576}')
    echo "$(date -u +%T) $n rss_gb $r" >> $R/out/weak/k7_mem_$lane.log
    awk -v r=${r:-0} 'BEGIN{exit !(r>30)}' && { echo "$(date -u +%T) $n RSS $r GB > 30: killed" >> $R/out/weak/run_k7.log; kill $pid; }
    sleep 30
  done
  wait $pid; rc=$?; echo "$(date -u +%T) $n exit $rc" >> $R/out/weak/run_k7.log
done
