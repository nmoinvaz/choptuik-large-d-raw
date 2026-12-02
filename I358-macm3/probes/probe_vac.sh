#!/bin/bash
# #358 premise probe: does near-vacuum data stay quiet (status 0, dispersal by t 7)? A = 1e-10 and 1e-6 at D 16.76,
# 20.043653, 30.068824 and 40.020065 (dx 4e-4), and at D 40.020065 and 60.001952 with dx 2e-4. cfl 0.3, floor 1e-3.
# Three processes at nice 10; each command capped at 900 s by perl's alarm.
{
set -u
PY=$HOME/venv-i358/bin/python
W=$HOME/Source/i358-probe
cd "$W/probes" || exit 1
echo "vac start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # n prefix dx amplitudes
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" p358_evolve_v4.py "$W/matter" "$1" "$2" --dx="$3" \
    --single="$4" > "$2.log" 2>&1
  echo "$2 exit $? $(date -u '+%H:%M:%S')"
}
( one 14.76 vac_D16.76 4e-4 1e-10,1e-6; one 18.043653 vac_D20 4e-4 1e-10,1e-6 ) &
( one 28.068824 vac_D30 4e-4 1e-10,1e-6; one 38.020065 vac_D40 4e-4 1e-10,1e-6 ) &
( one 38.020065 vac_D40_dx2e-4 2e-4 1e-10; one 58.001952 vac_D60_dx2e-4 2e-4 1e-10 ) &
wait
echo "vac end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
