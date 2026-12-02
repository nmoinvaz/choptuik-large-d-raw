#!/bin/bash
# #358 premise probe: is the large-D "collapse" of near-vacuum data a Courant instability? The scans' last status-2
# amplitudes rerun at cfl 0.15, 0.1 and 0.05 (ell_collapse.run()'s 0.3 before), floor 1e-3 of cfl dx as before. Three
# processes at nice 10; each command capped at 900 s by perl's alarm.
{
set -u
PY=$HOME/venv-i358/bin/python
W=$HOME/Source/i358-probe
cd "$W/probes" || exit 1
echo "cfl start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # n prefix cfl amplitudes
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" p358_evolve_v4.py "$W/matter" "$1" "$2" --dx=4e-4 \
    --cfl="$3" --single="$4" > "$2.log" 2>&1
  echo "$2 exit $? $(date -u '+%H:%M:%S')"
}
for c in 0.15 0.1 0.05; do
  ( one 58.001952 cfl_D60_c$c $c 1.4551915228366853e-12,1e-6
    one 38.020065 cfl_D40_c$c $c 2.44140625e-05,1.220703125e-05
    one 28.068824 cfl_D30_c$c $c 0.000390625,0.0001953125
    one 18.043653 cfl_D20_c$c $c 0.0015625,0.00078125 ) &
done
wait
echo "cfl end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
