#!/bin/bash
# #1220 follow-up on win2 (t3b): loop_1220.sh with three changes. (1) The D list and each D's chain state come from loop2/d_list.txt
# and loop2/states.tsv (D, folder of the pinned raw tree, git blob of the state), so the seven D whose states are in I19-win2/crawl and
# I461-win2/crawlB2 run too; the state's blob is checked against the list. (2) Its own folder loop2/ (claims, log, pushes); DLIST
# overrides the list (the pilot runs one D alone). (3) HOURS 16. Everything else, the jump, the gate, run_point_deg.sh settings, the
# memory rule and the push, is loop_1220.sh's. Registered in criteria.md sections 28 to 30.
# Per D the steps of criteria.md section 25: X_D<D> = the jump and ks gate from the stored chain state
# (chain_start_1220.sh, 4 threads); D<D>_chain = the jump copied, the chain state as the placeholder guess, then
# run_point_deg.sh at THREADS threads (DEG 2, KMAX 25, TRIES 10). A D whose jump does not converge or whose gate
# misses the bar gets no full run. No D starts after HOURS (46) or while free memory is short. Each finished D is
# pushed by push_far.sh. Launched once at BelowNormal (start_loop_1220.ps1); every child inherits it.
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export GCM_INTERACTIVE=never GIT_TERMINAL_PROMPT=0
RB=/c/Users/nathan/Source/i1177-run
LIVE=/c/Users/nathan/Source/raw-i1177-win2
RAWR=C:/Users/nathan/Source/raw-i1177-win2/I1220-win2
RAWB=$LIVE/I1220-win2
PINW=C:/Users/nathan/Source/raw-pinned-i1177
PINB=/c/Users/nathan/Source/raw-pinned-i1177
W=$RAWB/loop2
DLIST=${DLIST:-$W/d_list.txt}
PY=C:/Users/nathan/Source/venv-i1177/Scripts/python.exe
LANES=${LANES:-2}; THREADS=${THREADS:-6}; HOURS=${HOURS:-16}
END=$(( $(date +%s) + HOURS * 3600 ))
mkdir -p "$W/claim"
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> "$W/run.log"; }
mem_ok() {
  local v
  v=$(powershell.exe -NoProfile -Command '$o = Get-CimInstance Win32_OperatingSystem; "{0} {1}" -f [int]($o.FreePhysicalMemory/1MB), [int]($o.FreeVirtualMemory/1MB)' 2>/dev/null | tr -d '\r')
  set -- $v
  [ -n "${1:-}" ] && [ "$1" -ge 16 ] && [ "${2:-0}" -ge 20 ]
}
push() {
  until mkdir "$W/.pushlock" 2>/dev/null; do sleep 15; done
  perl -e 'alarm shift @ARGV; exec @ARGV' 1200 bash "$W/push_far.sh" "$LIVE" I1220-win2 "I1220-win2: $1" >> "$W/push.log" 2>&1
  echo "$(date -u '+%H:%M:%S') push rc $?" >> "$W/push.log"
  rmdir "$W/.pushlock"
}
point() {
  local L=$1 D=$2 D4 st X N t rc waited=0 sub blob
  D4=$("$PY" -c "print(f'{float(\"$D\"):.4f}')" | tr -d '\r')
  X=X_D$D; N=D${D}_chain
  sub=$(awk -F'\t' -v d="$D" '$1==d{print $2}' "$W/states.tsv" | tr -d '\r'); blob=$(awk -F'\t' -v d="$D" '$1==d{print $3}' "$W/states.tsv" | tr -d '\r')
  if [ -n "$sub" ] && [ -f "$PINB/$sub/anm_pin3_D$D4.npz" ]; then st=$PINW/$sub/anm_pin3_D$D4.npz
  else log "lane $L: D $D has no chain state, skipped"; return; fi
  [ "$(git hash-object "$PINB/$sub/anm_pin3_D$D4.npz")" = "$blob" ] || { log "lane $L: D $D: the state is not the registered blob $blob, skipped"; return; }
  [ -e "$RAWB/$N/job.log" ] && { log "lane $L: D $D has run before ($N/job.log), skipped"; return; }
  until mem_ok; do
    [ $(( waited % 6 )) = 0 ] && log "lane $L: D $D waits for memory (16 GB free, 20 GB commit headroom)"
    waited=$(( waited + 1 )); sleep 600
    [ "$(date +%s)" -lt "$END" ] || { log "lane $L: D $D not started, past the deadline"; return; }
  done
  t=$(date +%s)
  bash "$RB/chain_start_1220.sh" "$X" "$D" "$st" 1 4
  if ! grep -q '^  converged' "$RAWB/$X/jump/jump.log" 2>/dev/null || ! grep -qE '^gate ks [0-9]+' "$RAWB/$X/jump/ks_gate.log" 2>/dev/null; then
    log "lane $L: D $D: the jump or the gate failed ($X), no full run"; push "D $D jump or gate failed"; return
  fi
  mkdir -p "$RAWB/$N/guess" "$RAWB/$N/jump"
  cp -p "$RAWB/$X/jump/jump.log" "$RAWB/$X/jump/jump_s.jsonl" "$RAWB/$X/jump/jump_s_D$D4.npz" "$RAWB/$X/jump/ks_gate.log" "$RAWB/$N/jump/"
  cp -p "$PINB/$sub/anm_pin3_D$D4.npz" "$RAWB/$N/guess/guess_D$D4.npz"
  SRC=$RAWR/$N/guess/guess_D$D4.npz DEG=2 KMAX=25 TRIES=10 RAWR=$RAWR RAWB=$RAWB \
    bash "$RB/run_point_deg.sh" "$D" "$THREADS" "$N" >> "$W/run_$N.out" 2>&1
  rc=$?
  log "lane $L: D $D job rc $rc, $(( ($(date +%s) - t) / 60 )) min, $(grep -E '^(tail|kstar) rc' "$RAWB/$N/run.log" 2>/dev/null | tr '\n' ' ')"
  push "D $D full solve from the chain state (rc $rc)"
}
lane() {
  local L=$1 D
  while :; do
    [ "$(date +%s)" -lt "$END" ] || { log "lane $L: past the start deadline, ends"; return; }
    D=""
    for d in $(cat "$DLIST"); do
      if mkdir "$W/claim/D$d" 2>/dev/null; then D=$d; break; fi
    done
    [ -n "$D" ] || { log "lane $L: list done, ends"; return; }
    point "$L" "$D"
  done
}
log "start: lanes $LANES, threads $THREADS, hours $HOURS, $(wc -w < "$DLIST") D in the list ($DLIST)"
for i in $(seq 1 "$LANES"); do lane "$i" & sleep 90; done
wait
push "loop ended"
log "end"
exit 0
}
