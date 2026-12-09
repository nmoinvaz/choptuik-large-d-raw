#!/bin/bash
# at 01:45 UTC or when the N 32 unit ends, stop it and start N 48 with its floor watcher (criteria.md A11)
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
while systemctl --user is-active --quiet i1232-a-n32c && [ "$(date -u +%H%M)" -lt 0145 ]; do sleep 20; done
date -u '+%F %H:%M:%S switching' > $S/logs/switch.txt
systemctl --user stop i1232-a-n32c
systemd-run --user --unit=i1232-a-n48 --description="#1232 Stage A N 48 P2" bash $S/scripts/chain_A_N48.sh
sleep 30
systemd-run --user --unit=i1232-floorwatch --description="#1232 N 48 floor watcher" \
  /home/nathan/Source/venv-1169/bin/python -I $S/scripts/floor_watch.py $S/march/march_A_N48_P2.jsonl i1232-a-n48 --start 10.0
