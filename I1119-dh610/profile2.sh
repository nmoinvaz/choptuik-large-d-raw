#!/bin/bash
# #1119: after profile.sh (DONE), profile one residual of the D 20000 state (a 50) at ks 27918 and 51000 on 4 threads
# at nice 19, to compare its blocks and direct pairs with the D 50000 state's
set -u
R=$HOME/Source/i1119-run
W=$HOME/Source/choptuik-i1119
PY=$HOME/Source/venv-i1058/bin/python
STATE=$HOME/Source/choptuik-large-d-raw-1088a-live/I1098-dh610/ladder/kstime/L20000.npz
until [ -f "$R/DONE" ]; do sleep 60; done
cd "$W/hp" || exit 1
for ks in 27918 51000; do
  mkdir -p "$R/d20k_dump$ks"
  echo "$(date -u '+%F %T') d20k profile ks $ks start" >> "$R/status"
  MD_SERIES_PROFILE=1 MD_SERIES_DUMP="$R/d20k_dump$ks" HP_HORIZON_RELAXED=1 PYTHONPATH="$R/site" \
    nice -n 19 "$PY" "$R/ks_time.py" "$STATE" "$ks" --threads 4 --parts 8 --kc 260 > "$R/d20k_profile_ks$ks.log" 2>&1
  echo "$(date -u '+%F %T') d20k profile ks $ks exit $?" >> "$R/status"
  touch "$R/D20K$ks"
done
touch "$R/DONE2"
