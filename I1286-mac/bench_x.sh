#!/bin/bash
# the #1286 benchmark at the PR head with the chord-target fix (48c3cc0e): base fixedT adaptiveT adaptiveT fixedT base,
# the leg of bench.sh; fixedT and adaptiveT are fixed and adaptive at that head
set -u
O=$(cd "$(dirname "$0")" && pwd)
HP=${HP:-$HOME/Source/bench-1286/hp}
PY=${PY:-$HOME/Source/venv-md9/bin/python}
ST=$HP/data/lowD_states
SCR=${SCR:?scratch directory for the states}
cd "$HP" || exit 1
run() {  # mode rep flags...
  local mode=$1 rep=$2; shift 2
  local tag=b1286${mode}r${rep}
  mkdir "$SCR/states_${mode}_r${rep}" || exit 1
  echo "$(date -u '+%F %T') start $mode r$rep $*" >> "$O/stamps.log"
  timeout 5400 nice -n 10 "$PY" -u lowD_highM.py --start_w "$ST/lowDhm_D3.6000_M80.npz" --start_n "$ST/lowDhm_D3.6000_M96.npz" \
    --Ms 80,96,128 --dD 0.05 --D_end 3.475 --hours 1.5 --threads 4 --tag "$tag" \
    --out "$O/${mode}_r${rep}.jsonl" --points "$O/${mode}_r${rep}_points.jsonl" --states "$SCR/states_${mode}_r${rep}" \
    --allow_unraw "$@" > "$O/${mode}_r${rep}.log" 2>&1
  echo "$(date -u '+%F %T') end $mode r$rep rc $?" >> "$O/stamps.log"
}
run base 1
run fixedT 1 --chord_from 1e-8
run adaptiveT 1 --adaptive_chord
run adaptiveT 2 --adaptive_chord
run fixedT 2 --chord_from 1e-8
run base 2
echo "$(date -u '+%F %T') all done" >> "$O/stamps.log"
