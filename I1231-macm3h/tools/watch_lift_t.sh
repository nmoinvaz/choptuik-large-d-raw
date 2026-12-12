#!/bin/bash
# watch_lift_t.sh: run_point (pid file) is SIGSTOPped by t5's order B (2026-12-11), so its wall cap does not fire.
# Every 30 min append the lift's RSS, cpu and checkpoint age to logs/D3.125_M512_t.watch.log; SIGCONT run_point when
# the lift has exited; stand-in stop rules: RSS over 12 GB, or 07:46 UTC (12 h from launch), kill the lift tree.
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3h
RP=$(cat $O/logs/D3.125_M512_t.rp.pid); LP=$(cat $O/logs/D3.125_M512_t.lift.pid)
W=$O/logs/D3.125_M512_t.watch.log
CK=$HOME/Source/choptuik-i1236m3/hp/data/lowD_states/lift1231t_D3.1250_M512_ckpt.npz
i=0
while true; do
  st=$(ps -o stat= -p $LP | tr -d ' ')
  rss=$(ps -o rss= -p $LP | tr -d ' ')
  if [ -z "$st" ] || [ "$st" = "Z" ] || [ "${st#Z}" != "$st" ]; then
    echo "$(date -u '+%F %H:%M:%S UTC') lift exited (state '$st'); SIGCONT run_point $RP" >> $W
    kill -CONT $RP; exit 0
  fi
  gb=$(echo "scale=2; ${rss:-0}/1048576" | bc)
  echo "$(date -u '+%F %H:%M:%S UTC') lift $LP state $st cpu $(ps -o pcpu= -p $LP | tr -d ' ') RSS ${gb} GB ckpt mtime $(stat -f '%Sm' -t '%F %T local' $CK)" >> $W
  if [ "${rss:-0}" -gt 12582912 ]; then
    echo "$(date -u '+%F %H:%M:%S UTC') STOP memory ${gb} GB over 12 GB: killing the lift" >> $W
    for q in $(pgrep -P $LP); do kill -9 $q; done; kill -9 $LP; kill -CONT $RP; exit 3
  fi
  if [ "$(date -u +%Y%m%d%H%M)" -ge 202612120746 ]; then
    echo "$(date -u '+%F %H:%M:%S UTC') STOP 12 h cap from launch (07:46 UTC): killing the lift" >> $W
    for q in $(pgrep -P $LP); do kill -9 $q; done; kill -9 $LP; kill -CONT $RP; exit 4
  fi
  sleep 1800
done
