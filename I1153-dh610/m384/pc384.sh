#!/bin/bash
# pc384.sh STATE.npz RECORD.json QDIR : the walk's per-point check (h22/planchk/point_check.sh, t5's m401) on one state of any M:
# rii.py --check_only --sigma 7 --tilt --match out, on the stored plan and then on the state's own plan, logs QDIR/stored.log and
# QDIR/own.log, the walk's check_stored.py (factor 10) and own_gate.py (limit 10x the record's final |F|) on them. Changes from point_check.sh: the
# state and record are arguments (point_check.sh globs nh*_M320 in the walk's folder), /usr/bin/time takes -v on Linux (-l is
# BSD's; GNU time refuses it and runs nothing) and is skipped when absent, and no stop file is written anywhere (point_check.sh
# writes the walk's lane_stop.txt on an own-plan failure). Exit: 0 both pass; 1 the stored ratio is off; 3 own-plan |F| above
# 10x the record's |F|; 2 a run failed or a log has no |F| line. Env: PC_PY (python of rii.py, with PYTHONPATH as exported),
# PC_PYI (python of the check scripts, run isolated; default PC_PY), PC_HP (hp folder of the worktree, with i1274/rii.py),
# PC_TOOLS (the walk's planchk folder), PC_THREADS (10), PC_TIMEOUT (3600 s per run), DRY=1 prints the commands only.
set -u
ST=${1:?usage: pc384.sh STATE.npz RECORD.json QDIR}; REC=${2:?}; Q=${3:?}
PY=${PC_PY:?PC_PY: the python of the hp build}; HPD=${PC_HP:?PC_HP: the worktree hp folder}; TL=${PC_TOOLS:?PC_TOOLS: h22/planchk}
THR=${PC_THREADS:-10}; TMO=${PC_TIMEOUT:-3600}; PYI=${PC_PYI:-$PY}
stamp() { date -u '+%F %T'; }
mkdir -p "$Q"
TIMECMD=()
if [ -x /usr/bin/time ]; then
  if /usr/bin/time --version 2>&1 | grep -q GNU; then TIMECMD=(/usr/bin/time -v -o); else TIMECMD=(/usr/bin/time -l -o); fi
fi
one() {  # PLAN
  local plan=$1 log="$Q/$1.log" rc
  local cmd="cd $HPD && nice -n 10 timeout $TMO $PY i1274/rii.py $Q/$plan.jsonl $ST --sigma 7 --tilt --match out --plan $plan --check_only --threads $THR"
  echo "$(stamp) $cmd" | tee -a "$Q/commands.txt"
  [ -n "${DRY:-}" ] && return 0
  echo "start $(stamp)" > "$log"
  if [ ${#TIMECMD[@]} -gt 0 ]; then
    ( cd "$HPD" && "${TIMECMD[@]}" "$Q/$plan.time" nice -n 10 timeout "$TMO" "$PY" i1274/rii.py "$Q/$plan.jsonl" "$ST" --sigma 7 --tilt \
        --match out --plan "$plan" --check_only --threads "$THR" ) >> "$log" 2>&1
  else
    ( cd "$HPD" && nice -n 10 timeout "$TMO" "$PY" i1274/rii.py "$Q/$plan.jsonl" "$ST" --sigma 7 --tilt --match out --plan "$plan" \
        --check_only --threads "$THR" ) >> "$log" 2>&1
  fi
  rc=$?
  echo "end $(stamp)" >> "$log"; echo "run rc $rc" >> "$log"
  echo "$(stamp) $plan rc $rc: $(grep -E 'plan (stored|own); ' "$log" | cut -c1-200)" | tee -a "$Q/commands.txt"
  return $rc
}
one stored || { echo "$(stamp) PC384: stored run failed"; exit 2; }
one own || { echo "$(stamp) PC384: own run failed"; exit 2; }
[ -n "${DRY:-}" ] && exit 0
"$PYI" -I "$TL/check_stored.py" "$Q/stored.log" "$REC" --factor=10 | tee -a "$Q/commands.txt"; rs=${PIPESTATUS[0]}
lim=$("$PYI" -I -c "import json, sys; print('%.6e' % (10 * json.load(open(sys.argv[1]))['F']))" "$REC") || { echo "$(stamp) PC384: no |F| in $REC"; exit 2; }
og_out=$("$PYI" -I "$TL/own_gate.py" "$Q/own.log" --limit="$lim" 2>&1); og=$?
echo "$og_out" | tee -a "$Q/commands.txt"
if [ "$og" -ne 0 ]; then
  case "$og_out" in *"no own-plan"*) echo "$(stamp) PC384: no own-plan |F| line"; exit 2 ;; esac
  echo "$(stamp) PC384: own-plan |F| above $lim, 10x the final |F|"; exit 3
fi
[ "$rs" -ne 0 ] && { echo "$(stamp) PC384: stored |F| off the record by more than a factor of 10"; exit 1; }
echo "$(stamp) PC384: pass"
exit 0
