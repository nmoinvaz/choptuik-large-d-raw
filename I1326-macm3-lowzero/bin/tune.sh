#!/bin/bash
# usage: tune.sh OUT.json A W START M RHO [extra tune flags]; START is a record or a comma list p; 600 s limit
. "$HOME/Source/out-1326x3/bin/env.sh"
out=$1 A=$2 w=$3 start=$4 M=$5 rho=$6
shift 6
if [ -f "$start" ]; then from="--from=$start"; else from="--p=$start"; fi
mkdir -p "$(dirname "$out")"
cd "$WT/solver/inner_stokes" || exit 2
caffeinate -is nice -n 10 perl -e 'alarm 600; exec @ARGV' "$PY" -u third_zero.py tune --A="$A" --w="$w" "$from" \
  --M="$M" --rho="$rho" --prec=128 --num_tol=1e-22 --num_n=20 "$@" --out="$out" --log="${out%.json}.log" \
  > "${out%.json}.stdout" 2>&1
rc=$?
echo "$(date -u '+%F %T') rc $rc M $M rho $rho A $A w $w $out" >> "$OUT/tune_steps.log"
exit $rc
