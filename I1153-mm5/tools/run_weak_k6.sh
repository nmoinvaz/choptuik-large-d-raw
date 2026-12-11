#!/bin/bash
# order (k6): weak_dir.py on (a) resampled to M 512; hard stop at DEADLINE (epoch s); RSS sampled every 30 s, run killed above 42 GB
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
DEADLINE=$1; n=k5_a_D3.0220_M512
cd $HP_REPO/hp/i1153 || exit 2
left=$(( DEADLINE - $(date +%s) ))
nice -n 5 timeout $left $HP_REPO/.venv/bin/python -u $R/tools/weak_dir.py $R/states/$n.npz $R/out/weak/k6_$n.json --w 8 --threads 14 > $R/out/weak/k6_$n.log 2>&1 &
pid=$!
while kill -0 $pid 2>/dev/null; do
  r=$(ps -o rss= -p $(pgrep -P $pid | head -1; echo $pid) 2>/dev/null | awk '{s+=$1} END{printf "%.2f", s/1048576}')
  echo "$(date -u +%T) rss_gb $r" >> $R/out/weak/k6_mem.log
  awk -v r=${r:-0} 'BEGIN{exit !(r>42)}' && { echo "$(date -u +%T) RSS $r GB > 42: killed" >> $R/out/weak/run_k6.log; kill $pid; }
  sleep 30
done
wait $pid; st=$?; echo "$(date -u +%T) $n exit $st" >> $R/out/weak/run_k6.log
