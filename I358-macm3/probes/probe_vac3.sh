#!/bin/bash
# #358 premise probe, third part: near-vacuum data (A = 1e-10) at D 24 and 26 (dx 4e-4 and 2e-4) and at D 22 (dx 1e-4),
# to place the edge of the stable range. Three processes at nice 10; each command capped at 900 s.
{
set -u
PY=$HOME/venv-i358/bin/python
W=$HOME/Source/i358-probe
cd "$W/probes" || exit 1
echo "vac3 start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # n prefix dx amplitudes
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" p358_evolve_v4.py "$W/matter" "$1" "$2" --dx="$3" \
    --single="$4" > "$2.log" 2>&1
  echo "$2 exit $? $(date -u '+%H:%M:%S')"
}
( one 22 vac_D24_dx4e-4 4e-4 1e-10; one 24 vac_D26_dx4e-4 4e-4 1e-10; one 24 vac_D26_dx2e-4 2e-4 1e-10 ) &
( one 20 vac_D22_dx1e-4 1e-4 1e-10 ) &
( one 16 vac_D18_dx1e-4 1e-4 1e-10 ) &
wait
echo "vac3 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
