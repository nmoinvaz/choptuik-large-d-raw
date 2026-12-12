#!/bin/bash
# #1231: re-solve stored low-D states at higher M with hp/highm_check.py lift, in LANES lanes over one queue.
#     lowd_lift.sh LIVE REL
# LIVE is the raw clone, REL the task folder; REL/inputs holds list.txt (lines "D start_state M1,M2,...") and the
# states. Environment: PY (a python whose hpkernel matches HP), HP (that checkout's hp/), LANES (2), THREADS (4),
# HOURS (46: no lift starts later). A ladder ends at a lift that fails, at its time cap, or when two successive
# lifted Delta differ by less than 1e-25. After each point the folder is pushed by tools/push_far.sh.
{
set -u
LIVE=$1; REL=$2; O=$LIVE/$REL
: "${PY:?}" "${HP:?}"
LANES=${LANES:-2}; THREADS=${THREADS:-4}; HOURS=${HOURS:-46}
END=$(( $(date +%s) + HOURS * 3600 ))
TAG=lift1231
mkdir -p "$O/out" "$O/states" "$O/claim" "$HP/data/lowD_states"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> "$O/run.log"; }
# perl's alarm survives exec, so the lift dies by SIGALRM at its cap (rc 142); macOS has no timeout(1) everywhere
cap() { [ -n "${CAP:-}" ] && { echo "$CAP"; return; }; case $1 in 96|128|160|192) echo 21600;; 256) echo 28800;; 320) echo 28800;; 384) echo 28800;; *) echo 28800;; esac; }
push() {
  until mkdir "$O/.pushlock" 2>/dev/null; do sleep 15; done
  perl -e 'alarm shift @ARGV; exec @ARGV' 900 bash "$O/tools/push_far.sh" "$LIVE" "$REL" "$REL: $1" >> "$O/push.log" 2>&1
  echo "$(date -u '+%H:%M:%S') push rc $?" >> "$O/push.log"
  rmdir "$O/.pushlock"
}
lane() {
  local L=$1 item D f Ms prev last M t rc Df st val
  while :; do
    [ "$(date +%s)" -lt "$END" ] || { log "lane $L: past the start deadline, ends"; return; }
    item=""
    while read -r D f Ms; do
      [ -n "${D:-}" ] || continue
      if mkdir "$O/claim/D$D" 2>/dev/null; then item="$D $f $Ms"; break; fi
    done < "$O/inputs/list.txt"
    [ -n "$item" ] || { log "lane $L: queue empty, ends"; return; }
    read -r D f Ms <<< "$item"
    prev=$O/inputs/$f; last=""
    # lowD_dd names a state by dname(D): four decimals, six when D has more than four
    Df=$(cd "$HP" && "$PY" -c "import lowD_dd; print(lowD_dd.dname(float('$D')))")
    [ -n "$Df" ] || { log "lane $L: D $D: no state name from lowD_dd.dname, skipped"; continue; }
    log "lane $L: D $D from $f, M $Ms"
    for M in ${Ms//,/ }; do
      [ "$(date +%s)" -lt "$END" ] || { log "lane $L: D $D M $M not started, past the deadline"; break; }
      t=$(date +%s)
      (cd "$HP" && perl -e 'alarm shift @ARGV; exec @ARGV' "$(cap "$M")" nice -n 10 "$PY" -u highm_check.py lift --M="$M" \
        --start="$prev" --threads="$THREADS" --tag="$TAG" --out="$O/out/lift_D$D.jsonl" --no_dtau_timing ${LIFT_OPTS:-}) >> "$O/out/lift_D$D.log" 2>&1
      rc=$?
      st=$HP/data/lowD_states/${TAG}_D${Df}_M${M}.npz
      if [ "$rc" != 0 ] || [ ! -s "$st" ]; then
        log "lane $L: D $D M $M failed, rc $rc after $(( $(date +%s) - t )) s; ladder ends"
        cp -p "$HP"/data/lowD_states/${TAG}*_D${Df}_M${M}*.npz "$O/states/" 2>/dev/null
        break
      fi
      cp -p "$st" "$O/states/"; cp -p "$HP/data/lowD_states/${TAG}_p1_D${Df}_M${M}.npz" "$O/states/" 2>/dev/null
      val=$("$PY" -c "
import json, sys
r = [json.loads(l) for l in open('$O/out/lift_D$D.jsonl') if l.strip()][-1]
print(repr(r['Delta']), repr(r['Delta_lo']), r['F'])")
      log "lane $L: D $D M $M converged in $(( $(date +%s) - t )) s: Delta hi lo |F| $val"
      # (hi - hi) is exact for neighbouring values (Sterbenz), so the double-double difference needs no mpmath
      if [ -n "$last" ] && "$PY" -c "
a, b = [float(v) for v in '$last'.split()[:2]], [float(v) for v in '$val'.split()[:2]]
raise SystemExit(0 if abs((a[0] - b[0]) + (a[1] - b[1])) < 1e-25 else 1)"; then
        log "lane $L: D $D: the last two M differ by less than 1e-25, ladder ends"; break
      fi
      last=$val; prev=$st
    done
    push "D $D lifted (lane $L)"
  done
}
log "start: $REL, PY $PY, HP $HP ($(git -C "$HP" rev-parse --short=9 HEAD)), lanes $LANES, threads $THREADS, hours $HOURS, host $(hostname)"
for i in $(seq 1 "$LANES"); do lane "$i" & sleep 5; done
wait
push "lift script ended"
log "end"
exit 0
}
