#!/bin/bash
# the test of a change to #1286 (bench-1286t: the chord phase aims at 1e-28 in every pass, the solve's tol still ends it;
# diff in README.md), on the leg of bench.sh: fixedT adaptiveT adaptiveT fixedT
set -u
O=$(cd "$(dirname "$0")" && pwd)
HP=${HP:-$HOME/Source/bench-1286t/hp}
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
run fixedT 1 --chord_from 1e-8
run adaptiveT 1 --adaptive_chord
run adaptiveT 2 --adaptive_chord
run fixedT 2 --chord_from 1e-8
echo "$(date -u '+%F %T') test done" >> "$O/stamps.log"
