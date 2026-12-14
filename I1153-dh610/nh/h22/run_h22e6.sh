#!/bin/bash
# #1153 h22 chain 6 (t5's hc 14 Dec 2026, after D 3.01475's call 1): when the half step D 3.01475 (unit i1153h22f) ends converged, or at its
# floor with h22_floor_gate.py (v4) passing, D 3.0145 is built from it and solved at once (run_h22_s3g_from475.sh); a failing gate stops the chain for
# a report. Raw output is pushed after each part.
# systemd-run --user --unit=i1153h22g6 bash run_h22e6.sh
set -u
H=${H6:-$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/h22}
PY=$HOME/Source/venv-1153/bin/python3
RUNOUT=${RUNOUT:-$H/run.out}
log() { echo "$(date -u '+%F %T') UTC $*" >> $RUNOUT; }
push() { [ -n "${DRY:-}" ] || bash $HOME/Source/scratch1153/pushraw.sh I1153-dh610/nh/h22 "$1" >> $RUNOUT 2>&1; }
log "chain 6 start: waits for the half step D 3.01475 (unit i1153h22f), then the floor gate, then D 3.0145 from it"
while [ -z "${NOUNITWAIT:-}" ] && systemctl --user is-active -q i1153h22f; do sleep 30; done
RJ=($H/D3.01475/cj301475h22_D*_M384.json); JL=($H/D3.01475/cj301475h22_D*_M384.jsonl)
[ -f "${RJ[0]}" ] && [ -f "${JL[0]}" ] || { log "chain 6 ends: no 3.01475 json/jsonl: stop and report"; exit 7; }
conv=$($PY -I -c "import json,sys; print(json.load(open(sys.argv[1]))['converged'])" ${RJ[0]})
if [ "$conv" = True ]; then
  log "chain 6: D 3.01475 converged: no gate needed"
else
  $PY -I $H/h22_floor_gate.py ${RJ[0]} ${JL[0]} > $H/D3.01475/floor_gate.out 2>&1; grc=$?
  { echo; echo "Floor gate (h22_floor_gate.py, exit $grc):"; sed 's/^/    /' $H/D3.01475/floor_gate.out; } >> $H/D3.01475/README.md
  cat $H/D3.01475/floor_gate.out >> $RUNOUT
  if [ $grc != 0 ]; then
    push "I1153-dh610: h22 D 3.01475 floor gate failed"
    log "chain 6 ends: the floor gate failed: stop and report"; exit 4
  fi
  log "chain 6: the floor gate passed for D 3.01475"
fi
push "I1153-dh610: h22 D 3.01475 half step"
if [ -n "${DRY:-}" ]; then echo "WOULD run: bash $H/run_h22_s3g_from475.sh"; rc=0; else bash $H/run_h22_s3g_from475.sh; rc=$?; fi
push "I1153-dh610: h22 D 3.0145 from the 3.01475 state"
[ $rc = 0 ] || { log "chain 6 ends: D 3.0145 from 3.01475 exit $rc"; exit $rc; }
log "chain 6 end"
