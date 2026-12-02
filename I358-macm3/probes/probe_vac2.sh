#!/bin/bash
# #358 premise probe, second part: near-vacuum data (A = 1e-10) at the finer grids, dx 2e-4 and 1e-4, at D 14,
# 16.76, 20.043653, 24 and 30.068824. cfl 0.3, floor 1e-3. Three processes at nice 10; each command capped at 900 s.
{
set -u
PY=$HOME/venv-i358/bin/python
W=$HOME/Source/i358-probe
cd "$W/probes" || exit 1
echo "vac2 start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # n prefix dx amplitudes
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" p358_evolve_v4.py "$W/matter" "$1" "$2" --dx="$3" \
    --single="$4" > "$2.log" 2>&1
  echo "$2 exit $? $(date -u '+%H:%M:%S')"
}
( one 28.068824 vac_D30_dx2e-4 2e-4 1e-10; one 22 vac_D24_dx2e-4 2e-4 1e-10; one 18.043653 vac_D20_dx2e-4 2e-4 1e-10
  one 14.76 vac_D16.76_dx2e-4 2e-4 1e-10 ) &
( one 28.068824 vac_D30_dx1e-4 1e-4 1e-10; one 14.76 vac_D16.76_dx1e-4 1e-4 1e-10 ) &
( one 18.043653 vac_D20_dx1e-4 1e-4 1e-10; one 12 vac_D14_dx1e-4 1e-4 1e-10 ) &
wait
echo "vac2 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
