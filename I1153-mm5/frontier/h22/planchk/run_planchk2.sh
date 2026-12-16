#!/bin/bash
# run_planchk2.sh : t5's m397 item 2, after the first planchk (run_planchk.sh, --match valley) failed its factor-10 check on the inward layout.
# a. W40, W41, W42 with --match out --plan stored; each |F| within PC_FACTOR (10) of the walk record's final |F|, else stop.
# b. W40, W41, W42 with --match out --plan own; own_gate.py reports whether every |F| is at most 1e-20 (the lanes' resume rule).
# c. W38, W39 with --match valley --plan stored, then with --match out --plan stored (ratios reported, no stop).
# Runs are sequential, each rii.py --check_only (no jsonl is written). Test overrides: PC_Q, PC_PY, PC_H, PC_WT, DRY=1, PC_MUTATE=1 (the controls).
S=$HOME/Source; RAW=$S/raw-1274
H=${PC_H:-$RAW/I1153-mm5/frontier/h22}; Q=${PC_Q:-$H/planchk}
WT=${PC_WT:-$S/choptuik-i1294}; PY=${PC_PY:-$S/venv-1294/bin/python}
HERE=$(cd "$(dirname "$0")" && pwd)
F=${PC_FACTOR:-10}
P=$(sysctl -n hw.perflevel0.physicalcpu)
stamp() { date -u '+%F %T'; }
state() { ls "$H/$1"/nh*_M320.npz | grep -v ckpt; }
rec() { ls "$H/$1"/nh*_M320.json | grep -v ckpt; }
one() { # W MATCH PLAN
  w=$1; mt=$2; plan=$3; st=$(state "$w"); tag=${w}_${mt}_${plan}
  if [ "$(echo "$st" | wc -l)" -ne 1 ]; then echo "$(stamp) $w: state files: $st"; exit 2; fi
  out="$Q/$tag.jsonl"; log="$Q/$tag.log"
  cmd="cd $WT/hp && $PY i1274/rii.py $out $st --sigma 7 --tilt --match $mt --plan $plan --check_only --threads $P"
  echo "$(stamp) $cmd" | tee -a "$Q/commands2.txt"
  if [ -n "$DRY" ]; then return 0; fi
  echo "start $(stamp)" > "$log"
  ( cd "$WT/hp" && /usr/bin/time -l -o "$Q/$tag.time" nice -n 10 timeout 3600 "$PY" i1274/rii.py "$out" "$st" --sigma 7 --tilt --match "$mt" --plan "$plan" --check_only --threads "$P" ) >> "$log" 2>&1
  rc=$?
  echo "end $(stamp)" >> "$log"; echo "run rc $rc" >> "$log"
  echo "$(stamp) $tag rc $rc: $(grep -E 'plan (stored|own); ' "$log" | cut -c1-200)" | tee -a "$Q/commands2.txt"
  if [ $rc -ne 0 ]; then echo "$(stamp) PLANCHK2 STOP: $tag failed (rc $rc)"; exit 1; fi
}
ratio() { # W MATCH: the stored-plan |F| against the walk record
  python3 "$HERE/check_stored.py" "$Q/${1}_${2}_stored.log" "$(rec "$1")" --factor=$F ${PC_MUTATE:+--mutate} | sed "s/^/$1 $2 /" | tee -a "$Q/commands2.txt"
  return ${PIPESTATUS[0]}
}
echo "P $P" | tee "$Q/P2.txt"
if [ -n "$DRY" ]; then for w in W40 W41 W42; do one $w out stored; done; for w in W40 W41 W42; do one $w out own; done
  for w in W38 W39; do one $w valley stored; done; for w in W38 W39; do one $w out stored; done; echo "DRY: checks not run"; exit 0; fi
for w in W40 W41 W42; do one $w out stored; done
bad=0; for w in W40 W41 W42; do ratio $w out || bad=1; done
if [ $bad -ne 0 ]; then echo "$(stamp) PLANCHK2 STOP: an outward stored |F| is off the walk record by more than a factor of $F (stop and report)"; exit 1; fi
for w in W40 W41 W42; do one $w out own; done
python3 "$HERE/own_gate.py" "$Q"/W40_out_own.log "$Q"/W41_out_own.log "$Q"/W42_out_own.log --limit=1e-20 ${PC_MUTATE:+--mutate} | tee -a "$Q/commands2.txt"
gate=${PIPESTATUS[0]}
for w in W38 W39; do one $w valley stored; done
for w in W38 W39; do one $w out stored; done
for w in W38 W39; do ratio $w valley; ratio $w out; done
echo "$(stamp) planchk2 done, own gate exit $gate (0: every own-plan |F| at most 1e-20)"
exit $gate
