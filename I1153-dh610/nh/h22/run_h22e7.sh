#!/bin/bash
# #1153 h22 chain 7 (t5's hc 14 Dec 2026, after call 2 of D 3.01475): the junk_sigma_floor A/B. Once the unit of the half step (i1153h22f, stopped by
# stop_h22f_at_call4.sh when call 4 starts) and chain 6 (i1153h22g6) are gone, D 3.01475 is restarted from the end of call 3 with --junk_sigma_floor
# (run_h22_s3h_floor.sh, D3.01475f). When that ends converged, or at a floor that passes h22_floor_gate.py (v4), D 3.0145 is built from it and solved with the
# floor (run_h22_s3i_from475f.sh); a failing gate stops the chain for a report. Raw output is pushed after each part. t5's stop rule (call 1 with a cut under 2)
# is read by hand: stop this unit.
# systemd-run --user --unit=i1153h22g7 bash run_h22e7.sh
set -u
H=${H7:-$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/h22}
PY=$HOME/Source/venv-1153/bin/python3
RUNOUT=${RUNOUT:-$H/run.out}
log() { echo "$(date -u '+%F %T') UTC $*" >> $RUNOUT; }
push() { [ -n "${DRY:-}" ] || bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/h22 "$1" >> $RUNOUT 2>&1; }
log "chain 7 start: waits for units i1153h22f and i1153h22g6, then D 3.01475 from the end of call 3 with the floor, the floor gate, then D 3.0145 from it"
while [ -z "${NOUNITWAIT:-}" ] && { systemctl --user is-active -q i1153h22f || systemctl --user is-active -q i1153h22g6; }; do sleep 15; done
if [ -n "${DRY:-}" ]; then echo "WOULD run: bash $H/run_h22_s3h_floor.sh"; else bash $H/run_h22_s3h_floor.sh; fi
rc=$?; [ $rc = 0 ] || { log "chain 7 ends: the floor A/B (run_h22_s3h_floor.sh) exit $rc"; push "I1153-dh610: h22 D 3.01475 floor A/B exit $rc"; exit $rc; }
RJ=($H/D3.01475f/cj301475fh22_D*_M384.json); JL=($H/D3.01475f/cj301475fh22_D*_M384.jsonl)
[ -f "${RJ[0]}" ] && [ -f "${JL[0]}" ] || { log "chain 7 ends: no 3.01475f json/jsonl: stop and report"; exit 7; }
conv=$($PY -I -c "import json,sys; print(json.load(open(sys.argv[1]))['converged'])" ${RJ[0]})
if [ "$conv" = True ]; then
  log "chain 7: D 3.01475 converged: no gate needed"
else
  $PY -I $H/h22_floor_gate.py ${RJ[0]} ${JL[0]} > $H/D3.01475f/floor_gate.out 2>&1; grc=$?
  { echo; echo "Floor gate (h22_floor_gate.py, exit $grc):"; sed 's/^/    /' $H/D3.01475f/floor_gate.out; } >> $H/D3.01475f/README.md
  cat $H/D3.01475f/floor_gate.out >> $RUNOUT
  if [ $grc != 0 ]; then
    push "I1153-dh610: h22 D 3.01475f floor gate failed"
    log "chain 7 ends: the floor gate failed: stop and report"; exit 4
  fi
  log "chain 7: the floor gate passed for D 3.01475f"
fi
push "I1153-dh610: h22 D 3.01475f floor A/B"
if [ -n "${DRY:-}" ]; then echo "WOULD run: bash $H/run_h22_s3i_from475f.sh"; rc=0; else bash $H/run_h22_s3i_from475f.sh; rc=$?; fi
push "I1153-dh610: h22 D 3.0145 from the 3.01475f state"
[ $rc = 0 ] || { log "chain 7 ends: D 3.0145 from 3.01475f exit $rc"; exit $rc; }
log "chain 7 end"
