#!/bin/bash
# run_planchk.sh : t5's m393 item 2. W40, W41, W42: rii.py --check_only on the stored plan (three runs), the factor-2 check against the
# walk records' final |F| (stops the script if it fails: the chart is wrong), then on a fresh plan (three runs). The runs are sequential.
# PC_FACTOR (default 2, t5's m393) is the allowed ratio of the stored |F| to the walk record's. Test overrides: PC_Q, PC_PY, PC_H, PC_WT, DRY=1, PC_MUTATE=1 (the check's control).
S=$HOME/Source; RAW=$S/raw-1274
H=${PC_H:-$RAW/I1153-mm5/frontier/h22}; Q=${PC_Q:-$H/planchk}
WT=${PC_WT:-$S/choptuik-i1294}; PY=${PC_PY:-$S/venv-1294/bin/python}
HERE=$(cd "$(dirname "$0")" && pwd)
P=$(sysctl -n hw.perflevel0.physicalcpu)
stamp() { date -u '+%F %T'; }
state() { ls "$H/$1"/nh*_M320.npz | grep -v ckpt; }
one() { # W PLAN
  w=$1; plan=$2; st=$(state "$w")
  if [ "$(echo "$st" | wc -l)" -ne 1 ]; then echo "$(stamp) $w: state files: $st"; exit 2; fi
  out="$Q/${w}_${plan}.jsonl"; log="$Q/${w}_${plan}.log"
  cmd="cd $WT/hp && $PY i1274/rii.py $out $st --sigma 7 --tilt --match valley --plan $plan --check_only --threads $P"
  echo "$(stamp) $cmd" | tee -a "$Q/commands.txt"
  if [ -n "$DRY" ]; then return 0; fi
  echo "start $(stamp)" > "$log"
  ( cd "$WT/hp" && /usr/bin/time -l -o "$Q/${w}_${plan}.time" nice -n 10 timeout 3600 "$PY" i1274/rii.py "$out" "$st" --sigma 7 --tilt --match valley --plan "$plan" --check_only --threads "$P" ) >> "$log" 2>&1
  rc=$?
  echo "end $(stamp)" >> "$log"; echo "run rc $rc" >> "$log"
  echo "$(stamp) $w $plan rc $rc: $(grep -E 'plan (stored|own); ' "$log" | cut -c1-200)" | tee -a "$Q/commands.txt"
  if [ $rc -ne 0 ]; then echo "$(stamp) PLANCHK STOP: $w $plan failed (rc $rc)"; exit 1; fi
}
echo "P $P" | tee "$Q/P.txt"
for w in W40 W41 W42; do one $w stored; done
if [ -n "$DRY" ]; then for w in W40 W41 W42; do one $w own; done; echo "DRY: check not run"; exit 0; fi
bad=0
for w in W40 W41 W42; do
  json=$(ls "$H/$w"/nh*_M320.json | grep -v ckpt)
  python3 "$HERE/check_stored.py" "$Q/${w}_stored.log" "$json" --factor=${PC_FACTOR:-2} ${PC_MUTATE:+--mutate} | sed "s/^/$w /" | tee -a "$Q/commands.txt" || true
  python3 "$HERE/check_stored.py" "$Q/${w}_stored.log" "$json" --factor=${PC_FACTOR:-2} ${PC_MUTATE:+--mutate} >/dev/null || bad=1
done
if [ $bad -ne 0 ]; then echo "$(stamp) PLANCHK STOP: a stored |F| is off the walk record by more than a factor of ${PC_FACTOR:-2}: the chart is wrong"; exit 1; fi
for w in W40 W41 W42; do one $w own; done
echo "$(stamp) planchk done"
