#!/bin/bash
# usage: zero.sh M RHO OUT.json P [extra m7_zero_mp.py options]; full Newton at one radius, default numerics
. "$HOME/Source/out-1326x3/bin/env.sh"
M=$1 rho=$2 out=$3 p=$4
shift 4
mkdir -p "$(dirname "$out")"
cd "$WT/solver/inner_stokes" || exit 2
caffeinate -is nice -n 10 "$PY" -u third_zero.py zero --M="$M" --rho="$rho" --p="$p" --out="$out" \
  --log="${out%.json}.log" "$@" > "${out%.json}.stdout" 2>&1
rc=$?
echo "$(date -u '+%F %T') rc $rc zero M $M rho $rho $out" >> "$OUT/zero_steps.log"
exit $rc
