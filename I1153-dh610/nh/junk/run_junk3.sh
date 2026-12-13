#!/bin/bash
# #1153 junk, third start (t5's hc 11:04 UTC 13 Dec): A (planted truth at D 3.0193) then B (the case at D 3.0184), alone on dh610,
# venv-1153 with the walk worktree's driver overlay, 10 threads, per-run caps (A 10 h, B 10 h). C passed on 13 Dec (06:49 UTC).
# A miss at A stops the chain. systemd-run --user --unit=i1153junk3 bash run_junk3.sh
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh
J=$RAW/junk
PY=$HOME/Source/venv-1153/bin/python3
export PYTHONPATH=$HOME/Source/scratch1153/overlay
log() { echo "$(date -u '+%F %T') UTC $*" >> $J/run.out; }
for u in i1153ab320v1274 i1153ab320v1153 i1153nh16t10 i1153nh16 i1153junk2; do
  while systemctl --user is-active -q $u; do sleep 30; done
done
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
REV=$(git rev-parse --short=8 HEAD)
run() {  # name state cap (s) extra flags
  local name=$1 state=$2 cap=$3; shift 3
  log "$name start, rev $REV, threads 10, timeout $cap s"
  timeout $cap nice -n 10 $PY -u i1153/pilot.py $state $J/$name --tag junk$name --threads 10 --start_max 1e-2 --tol 1e-12 \
    --floor_cut 10 "$@" >> $J/logs/$name.out 2>&1
  local rc=$?
  log "$name end rc $rc"
  return $rc
}
log "chain 3 start (A then B, alone)"
$PY -u $J/junk_check.py --selftest >> $J/run.out 2>&1 || { log "the checker's selftest failed: stop"; exit 4; }
run A $RAW/cont384/D3.0193/c30193qs_D3.0193_M384.npz 36000 --junk 8 --it_max 6
$PY -u $J/junk_check.py A $J/A/junkA_D3.0193_M384.json >> $J/run.out 2>&1 || { log "A missed its pass: stop"; exit 6; }
run B $RAW/cont384/D3.0184/c30184qs_D3.0184_M384.npz 36000 --junk 8 --it_max 6
log "chain 3 end rc $?"
