#!/bin/bash
# RSS of every weak_dir python process every 30 s into out/weak/k7_rss.log; alert only, kills nothing
R=$HOME/Source/choptuik-large-d-raw/I1153-mm5
while pgrep -f "weak_dir.py .*k7_" >/dev/null; do
  tot=0; line="$(date -u +%T)"
  for p in $(pgrep -f "python.*weak_dir.py"); do
    g=$(ps -o rss= -p $p | awk '{printf "%.2f", $1/1048576}'); nm=$(ps -o command= -p $p | grep -o "k7_[A-Za-z0-9_.]*json" | head -1)
    line="$line $nm $g"; tot=$(awk -v a=$tot -v b=$g 'BEGIN{print a+b}')
  done
  echo "$line total $tot" >> $R/out/weak/k7_rss.log
  awk -v r=$tot 'BEGIN{exit !(r>42)}' && echo "$(date -u +%T) ALERT total RSS $tot GB > 42, nothing killed" >> $R/out/weak/run_k7.log
  sleep 30
done
