#!/bin/bash
# #1231, unit i1231-lift2: lowd_lift.sh over inputs/list.txt in two single-lane runs. Lane A starts now. Lane B starts when the
# unit WAIT_UNIT (the first lift unit, i1231-lift) is inactive or failed, so at most two lifts (THREADS each) run on the machine.
# A lane takes the next unclaimed point of the list (claim/D<D>), so a point is run once whichever lane reaches it first.
#     i1231_lift2.sh LIVE REL        environment: PY, HP, THREADS (5), HOURS (46), WAIT_UNIT (i1231-lift)
{
set -u
LIVE=$1; REL=$2; O=$LIVE/$REL
: "${PY:?}" "${HP:?}"
WAIT_UNIT=${WAIT_UNIT:-i1231-lift}
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC lift2: $*" >> "$O/run.log"; }
export PY HP THREADS=${THREADS:-5} HOURS=${HOURS:-46} LANES=1
log "lane A starts"
bash "$O/tools/lowd_lift.sh" "$LIVE" "$REL" &
A=$!
while :; do
  s=$(systemctl --user is-active "$WAIT_UNIT" 2>&1)
  case $s in inactive|failed) break;; esac
  sleep 300
done
log "$WAIT_UNIT is $s, lane B starts"
bash "$O/tools/lowd_lift.sh" "$LIVE" "$REL" &
B=$!
wait "$A" "$B"
log "both lanes ended"
exit 0
}
