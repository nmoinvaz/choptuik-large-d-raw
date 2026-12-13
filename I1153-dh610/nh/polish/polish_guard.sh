#!/bin/bash
# t5's stop rule for the polish test (hc 17:42 UTC 13 Dec): on the first jsonl row with it 1, stop the unit i1153polish when lam is below 1
# or |F| is above 1e-20. usage: polish_guard.sh JSONL UNIT | --selftest
verdict() {  # jsonl -> prints stop|go|wait
  jq -rs 'map(select(.it==1)) | if length==0 then "wait" elif (.[0].lam<1 or .[0].F>1e-20) then "stop" else "go" end' "$1"
}
if [ "${1:-}" = "--selftest" ]; then
  T=$(mktemp -d); bad=0
  echo '{"it":0,"F":9.6e-17}' > $T/w; echo '{"it":0,"F":9.6e-17}
{"it":1,"F":1e-22,"lam":1.0}' > $T/g; echo '{"it":0,"F":9.6e-17}
{"it":1,"F":1e-22,"lam":0.5}' > $T/l; echo '{"it":0,"F":9.6e-17}
{"it":1,"F":1e-19,"lam":1.0}' > $T/f
  for c in "w wait" "g go" "l stop" "f stop"; do set -- $c; v=$(verdict $T/$1); echo "selftest $1: $v (want $2)"; [ "$v" = "$2" ] || bad=1; done
  [ $bad = 0 ] && echo "selftest: ok" || { echo "selftest: WRONG"; exit 1; }
  exit 0
fi
J=$1; U=$2
log() { echo "$(date -u '+%F %T') UTC guard: $*" >> $(dirname $J)/guard.out; }
while systemctl --user is-active -q $U; do
  if [ -e "$J" ]; then
    v=$(verdict "$J")
    if [ "$v" = stop ]; then log "stop rule fired: $(jq -c 'select(.it==1)|{F,lam,dz}' "$J" | head -n 1)"; systemctl --user stop $U; exit 0; fi
    [ "$v" = go ] && { log "call 1 passed the rule: $(jq -c 'select(.it==1)|{F,lam,dz}' "$J" | head -n 1)"; exit 0; }
  fi
  sleep 30
done
