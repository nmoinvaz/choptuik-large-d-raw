#!/bin/bash
# #1153 h22 chain 5 (t5's word, hc of 14 Dec 2026 after 09:51 UTC): if stage 2 of chain 4 ends at its floor (the floor rule or a failed line
# search, not a rising |F|) with |F| below 1e-9 and Delta moving less than 1e-10 between its last two states, stage 3 starts at once from the
# 22-node _fail state (Z1FAIL=1): its first point, stage 1, the rest. h22_floor_gate.py holds the three conditions (selftest and mutants); a
# failing gate stops the chain for a report. Chain 4 (run_h22d.sh) is not touched: it ends itself when stage 2 exits 7 (h22_check conv FAIL at
# its floor), and this chain takes over then. If stage 2 passes, chain 4 goes on by itself and this chain ends without a stage.
# systemd-run --user --unit=i1153h22e bash run_h22e.sh
set -u
H=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/h22
PY=$HOME/Source/venv-1153/bin/python3
P=${P5:-$H/D3.0150}
RUNOUT=${RUNOUT:-$H/run.out}
log() { echo "$(date -u '+%F %T') UTC $*" >> $RUNOUT; }
stage() { if [ -n "${DRY:-}" ]; then echo "WOULD run: $*"; return 0; fi; env "$@"; }
n0=$(grep -c 'chain 4 ends' $RUNOUT)
log "chain 5 start: waits for stage 2 of chain 4 to end (unit i1153h22d), then the floor gate, then stage 3 first point, stage 1, stage 3 rest"
while [ -z "${NOUNITWAIT:-}" ] && systemctl --user is-active -q i1153h22d; do sleep 30; done
sleep ${POSTWAIT:-0}   # tests only: time for a fake log line to arrive
last=$(grep 'chain 4 ends' $RUNOUT | tail -n 1)
[ "$(grep -c 'chain 4 ends' $RUNOUT)" -gt $n0 ] || { log "chain 5: chain 4 ended without a 'chain 4 ends' line (or went on past stage 2): nothing to do"; exit 0; }
case "$last" in
  *"run_h22_s2d.sh exit 7") ;;
  *) log "chain 5: chain 4 ended otherwise ($last): nothing to do"; exit 0;;
esac
for u in i1153junk3 i1153ab320v1274 i1153ab320v1153 i1153nh16t10 i1153nh16 i1153polish i1153walkj i1153walkj2 i1153floorj2 i1153h22 i1153h22b i1153w16; do
  systemctl --user is-active -q $u && { log "chain 5: unit $u active: not starting"; exit 3; }
done
RJ=($P/cj30150h22_D*_M384.json); JL=($P/cj30150h22_D*_M384.jsonl)
[ -f "${RJ[0]}" ] && [ -f "${JL[0]}" ] || { log "chain 5: no stage 2 json/jsonl: stop and report"; exit 7; }
$PY -I $H/h22_floor_gate.py ${RJ[0]} ${JL[0]} > $P/floor_gate.out 2>&1; grc=$?
{ echo; echo "Floor gate (h22_floor_gate.py, exit $grc):"; sed 's/^/    /' $P/floor_gate.out; } >> $P/README.md
cat $P/floor_gate.out >> $RUNOUT
FS=($P/cj30150h22_D*_M384_fail.npz $P/cj30150h22_D*_M384.npz)   # where the floor sits (t5: report it), before stage 3 starts
for f in "${FS[@]}"; do [ -f "$f" ] && { FB=$f; break; }; done
if [ -n "${FB:-}" ] && [ -z "${DRY:-}" ]; then
  mkdir -p $H/fblocks
  ( cd $HOME/Source/choptuik-1153-nh/hp && PYTHONPATH=$HOME/Source/scratch1153/overlay nice -n 10 $PY -u i1153/fblocks.py $FB --threads 10 ) \
    > $H/fblocks/stage2_final_D3.0150.out 2>&1; log "chain 5: fblocks of ${FB##*/} rc $?"
fi
if [ $grc != 0 ]; then
  [ -n "${DRY:-}" ] || bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/h22 "I1153-dh610: h22 stage 2 floor gate failed" >> $RUNOUT 2>&1
  log "chain 5 ends: the floor gate failed: stop and report"; exit 4
fi
NW=$($PY -I $H/window_log.py --next ${JL[0]} 2>> $RUNOUT); wrc=$?
case $wrc in
  0) log "chain 5: next window $NW from stage 2";;
  4) NW=32; log "chain 5: stage 2 has a full window and no edge (old pilot), so no gap test: the next window is 32 (a choice, to report)";;
  *) log "chain 5 ends: window rule rc $wrc ($NW): stop and report"; exit 9;;
esac
[ -n "${DRY:-}" ] || echo $NW > $H/window_next.txt
log "chain 5: the floor gate passed: stage 3 from the 22-node _fail state of D 3.0150, window $NW"
stage PTS=3.0145 Z1FAIL=1 bash $H/run_h22_s3e_walk.sh; rc=$?
[ $rc = 0 ] || { log "chain 5 ends: stage 3 first point exit $rc"; exit $rc; }
stage bash $H/run_h22_s1_null.sh; rc=$?
[ $rc = 0 ] || { log "chain 5 ends: stage 1 exit $rc"; exit $rc; }
stage Z1FAIL=1 bash $H/run_h22_s3e_walk.sh; rc=$?
[ $rc = 0 ] || { log "chain 5 ends: stage 3 rest exit $rc"; exit $rc; }
log "chain 5 end"
