#!/bin/bash
# RSS of the k10 python processes every 30 s into out/weak/k11_rss.log; alert only, kills nothing
R=$HOME/Source/choptuik-large-d-raw/I1153-mm5
while pgrep -f "run_weak_k11.sh" >/dev/null; do
  tot=0; line="$(date -u +%T)"
  for p in $(pgrep -f "python.*(weak_dir).py.*k11_"); do
    g=$(ps -o rss= -p $p | awk '{printf "%.2f", $1/1048576}'); tot=$(awk -v a=$tot -v b=$g 'BEGIN{print a+b}')
  done
  echo "$line total $tot" >> $R/out/weak/k11_rss.log
  awk -v r=$tot 'BEGIN{exit !(r>42)}' && echo "$(date -u +%T) ALERT total RSS $tot GB > 42, nothing killed" >> $R/out/weak/run_k11.log
  sleep 30
done
