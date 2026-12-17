#!/bin/bash
# point_check.sh W... : t5's m401 per-point check on each converged walk state (rii.py --check_only, --match out, venv-1274, 4 threads, nice 10).
# Per point: stored plan, then own (fresh) plan. Stored |F| within PC_FACTOR (10) of the walk record's final |F| (check_stored.py), else the point is reported.
# Own |F| at most 1e-20 (own_gate.py), else lane_stop.txt is written for both lanes. Four numbers per point go to points.md: record, stored, own, own_plan_steps.
# Exit: 0 all pass; 1 a stored ratio is off (no stop file); 3 an own gate failed (stop file written); 2 a run failed or a state file is missing (nothing written).
# Test overrides: PC_H, PC_Q, PC_PY, PC_WT, PC_STOP (stop file), SKIP_RUN=1 (use the logs in PC_Q), PC_MUTATE=1 (the controls), DRY=1.
S=$HOME/Source; RAW=$S/raw-1274
H=${PC_H:-$RAW/I1153-mm5/frontier/h22}; Q=${PC_Q:-$H/planchk}
WT=${PC_WT:-$S/choptuik-i1294}; PY=${PC_PY:-$S/venv-1274/bin/python}
STOP=${PC_STOP:-$H/lane_stop.txt}
HERE=$(cd "$(dirname "$0")" && pwd)
F=${PC_FACTOR:-10}; THR=${PC_THREADS:-4}
stamp() { date -u '+%F %T'; }
state() { ls "$H/$1"/nh*_M320.npz 2>/dev/null | grep -v ckpt | grep -v 'h22wc_'; }
rec() { ls "$H/$1"/nh*_M320.json 2>/dev/null | grep -v ckpt | grep -v 'h22wc_'; }
one() { # W PLAN
  w=$1; plan=$2; st=$(state "$w"); tag=${w}_pt_${plan}
  if [ "$(echo "$st" | wc -l)" -ne 1 ] || [ -z "$st" ]; then echo "$(stamp) $w: state files: '$st'" | tee -a "$Q/commands3.txt"; return 2; fi
  out="$Q/$tag.jsonl"; log="$Q/$tag.log"
  cmd="cd $WT/hp && nice -n 10 $PY i1274/rii.py $out $st --sigma 7 --tilt --match out --plan $plan --check_only --threads $THR"
  echo "$(stamp) $cmd" | tee -a "$Q/commands3.txt"
  [ -n "$DRY" ] && return 0
  [ -n "$SKIP_RUN" ] && return 0
  echo "start $(stamp)" > "$log"
  ( cd "$WT/hp" && /usr/bin/time -l -o "$Q/$tag.time" nice -n 10 timeout 3600 "$PY" i1274/rii.py "$out" "$st" --sigma 7 --tilt --match out --plan "$plan" --check_only --threads "$THR" ) >> "$log" 2>&1
  rc=$?
  echo "end $(stamp)" >> "$log"; echo "run rc $rc" >> "$log"
  echo "$(stamp) $tag rc $rc: $(grep -E 'plan (stored|own); ' "$log" | cut -c1-200)" | tee -a "$Q/commands3.txt"
  return $rc
}
worst=0
for w in "$@"; do
  one "$w" stored || { echo "$(stamp) POINT CHECK: $w stored run failed"; worst=2; continue; }
  one "$w" own || { echo "$(stamp) POINT CHECK: $w own run failed"; worst=2; continue; }
  [ -n "$DRY" ] && continue
  r=$(rec "$w")
  python3 "$HERE/check_stored.py" "$Q/${w}_pt_stored.log" "$r" --factor=$F ${PC_MUTATE:+--mutate} | sed "s/^/$w /" | tee -a "$Q/commands3.txt"; rs=${PIPESTATUS[0]}
  python3 "$HERE/own_gate.py" "$Q/${w}_pt_own.log" --limit=1e-20 ${PC_MUTATE:+--mutate} | tee -a "$Q/commands3.txt"; og=${PIPESTATUS[0]}
  python3 - "$w" "$r" "$Q" <<'PY' | tee -a "$Q/points.md"
import json, re, sys
w, r, q = sys.argv[1:4]
rj = json.load(open(r))
def F(p, k):
    m = re.search(k + r"; \|F\| ([0-9.]+e[+-][0-9]+)", open(p).read()); return float(m.group(1)) if m else float("nan")
rec, st, own = float(rj["F"]), F(f"{q}/{w}_pt_stored.log", "plan stored"), F(f"{q}/{w}_pt_own.log", "plan own")
print(f"| {w} | {rec:.3e} | {st:.3e} | {st/rec:.3f} | {own:.3e} | {rj.get('own_plan_steps')} | {rj.get('steps_tilted')} |")
PY
  if [ $og -ne 0 ]; then
    if grep -q "no own-plan" <(python3 "$HERE/own_gate.py" "$Q/${w}_pt_own.log" --limit=1e-20 2>&1); then worst=2
    else echo "$(stamp) POINT CHECK STOP: $w own-plan |F| above 1e-20: lane_stop.txt written for both lanes" | tee -a "$Q/commands3.txt"; echo "$(stamp) point_check.sh: $w own-plan |F| above 1e-20 (t5 m401)" > "$STOP"; [ $worst -lt 3 ] && worst=3; fi
  fi
  [ $rs -ne 0 ] && { echo "$(stamp) POINT CHECK: $w stored |F| off the walk record by more than a factor of $F (report)" | tee -a "$Q/commands3.txt"; [ $worst -eq 0 ] && worst=1; }
done
exit $worst
