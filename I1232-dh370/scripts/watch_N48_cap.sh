#!/bin/bash
# t5's rule for the N 48 march of #1232 (hc 2026-12-08): a solver-reach test only. Stop the march when it reaches 2.9+1i
# (no Im D leg follows), or 2 h after its start (2026-12-08 23:07:33 UTC), whatever the state.
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
CAP=$(date -u -d '2026-12-09 01:07:33' +%s)
while systemctl --user is-active --quiet i1232-n48c; do
  if grep -q "REACHED 2.9+1i" $S/logs/march_N48_cut.log; then
    systemctl --user stop i1232-n48c; echo "$(date -u '+%F %H:%M:%S') stopped at REACHED 2.9+1i (no Im D leg)" > $S/logs/n48_stop.txt; exit 0
  fi
  if [ $(date -u +%s) -ge $CAP ]; then
    systemctl --user stop i1232-n48c; echo "$(date -u '+%F %H:%M:%S') stopped at the 2 h cap" > $S/logs/n48_stop.txt; exit 0
  fi
  sleep 2
done
echo "$(date -u '+%F %H:%M:%S') the march ended by itself: $(tail -n 2 $S/logs/march_N48_cut.log | tr '\n' '|')" > $S/logs/n48_stop.txt
