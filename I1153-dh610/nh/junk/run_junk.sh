#!/bin/bash
# #1153 junk: C (control), A (planted truth), B (the case), one at a time, 10 threads, 8 h cap counted from the start of C; it waits for
# the nullvec step 9 unit. A miss at C or A stops the chain. systemd-run --user --unit=i1153junk bash run_junk.sh
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh
J=$RAW/junk
PY=$HOME/Source/venv-1153/bin/python3
export PYTHONPATH=$HOME/Source/scratch1153/overlay
log() { echo "$(date -u '+%F %T') UTC $*" >> $J/run.out; }
while systemctl --user is-active -q i1153nv3; do sleep 30; done
T0=$(date +%s)
CAP=28800
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
REV=$(git rev-parse --short=8 HEAD)
run() {  # name state per-run cap (s) extra flags
  local name=$1 state=$2 cap=$3; shift 3
  local left=$((CAP - ($(date +%s) - T0)))
  [ $left -lt $cap ] && cap=$left
  [ $cap -gt 600 ] || { log "$name: only $left s of the cap left, not started"; return 7; }
  log "$name start, rev $REV, threads 10, timeout $cap s"
  timeout $cap nice -n 10 $PY -u i1153/pilot.py $state $J/$name --tag junk$name --threads 10 --start_max 1e-2 --tol 1e-12 \
    --floor_cut 10 "$@" >> $J/logs/$name.out 2>&1
  local rc=$?
  log "$name end rc $rc"
  return $rc
}
log "chain start (nullvec step 9 ended)"
$PY -u $J/junk_check.py --selftest >> $J/run.out 2>&1 || { log "the checker's selftest failed: stop"; exit 4; }
run C $RAW/cont384/D3.0184/c30184qs_D3.0184_M384.npz 5400 --junk 8 --junk_keep --it_max 1
$PY -u $J/junk_check.py C $J/C/junkC_D3.0184_M384.jsonl >> $J/run.out 2>&1 || { log "C missed its pass: stop"; exit 5; }
run A $RAW/cont384/D3.0193/c30193qs_D3.0193_M384.npz 16200 --junk 8 --it_max 6
$PY -u $J/junk_check.py A $J/A/junkA_D3.0193_M384.json >> $J/run.out 2>&1 || { log "A missed its pass: stop"; exit 6; }
run B $RAW/cont384/D3.0184/c30184qs_D3.0184_M384.npz 20000 --junk 8 --it_max 6
log "chain end rc $?"
