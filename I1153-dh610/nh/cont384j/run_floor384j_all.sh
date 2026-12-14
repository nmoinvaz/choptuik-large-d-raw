#!/bin/bash
# t5's floor calls (hc 19:41 UTC 13 Dec 2026, moved by hc 00:35 UTC 14 Dec): after the walk and its extension (run_walk384j.sh,
# run_walk384j_ext.sh) have ended or stopped, one more junk call per point that passed, in walk order, one point at a time, 10 threads, from the
# point's converged state into its folder, tag cj<D>f. A shift above 1e-13 stops the chain (floor_check.py).
# systemd-run --user --unit=i1153floorj2 bash run_floor384j_all.sh      DRY=1 prints the points and runs nothing
set -u
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/cont384j
PY=$HOME/Source/venv-1153/bin/python3
CAP=36000
if [ -n "${DRY:-}" ]; then log() { echo "LOG $*"; }; else log() { echo "$(date -u '+%F %T') UTC $*" >> $O/floor.out; }; fi
if [ -z "${DRY:-}" ]; then until ! systemctl --user is-active -q i1153walkj && ! systemctl --user is-active -q i1153walkj2; do sleep 60; done; fi
PTS=($(grep -oE "point [0-9.]+ PASS" $O/run.out | awk '{print $2}' | awk '!seen[$0]++'))
log "floor chain start, ${#PTS[@]} points: ${PTS[*]}"
[ -n "${DRY:-}" ] && exit 0
[ ${#PTS[@]} -gt 0 ] || exit 4
export PYTHONPATH=$HOME/Source/scratch1153/overlay
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
log "rev $(git rev-parse --short=8 HEAD)"
for D in "${PTS[@]}"; do
  t=cj${D//./}; P=$O/D$D
  [ -f $P/${t}f_D*_M384.json ] 2>/dev/null && { log "point $D floor call already done"; continue; }
  S=$(ls $P/${t}_D*_M384.npz 2>/dev/null | head -n 1)
  [ -f "$S" ] || { log "point $D: no converged state in $P"; exit 6; }
  log "point $D floor call start from $(basename $S)"
  timeout $CAP nice -n 10 $PY -u i1153/pilot.py $S $P --tag ${t}f --threads 10 --junk 8 --tol 1e-15 --it_max 2 > $O/logs/floor_$D.out 2>&1
  log "point $D pilot rc $?"
  J=$(ls $P/${t}f_D*_M384.jsonl 2>/dev/null | head -n 1)
  $PY $O/floor_check.py $J $(ls $P/${t}_D*_M384.jsonl | head -n 1) > $P/floor_check_$D.out 2>&1; rc=$?
  { echo; echo "Floor call (run_floor384j_all.sh, tag ${t}f): floor_check.py exit $rc"; sed 's/^/    /' $P/floor_check_$D.out; } >> $P/README.md
  if [ $rc = 0 ]; then log "point $D FLOOR PASS"; elif [ $rc = 2 ]; then log "point $D FLOOR NOCALL (the start is already below tol)"; else log "point $D FLOOR FAIL rc $rc"; fi
  bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/cont384j "I1153-dh610: cont384j D $D, floor call" >> $O/floor.out 2>&1 \
    || log "push of point $D failed"
  [ $rc = 0 ] || [ $rc = 2 ] || exit 7
done
log "floor chain end: ${#PTS[@]} points done"
