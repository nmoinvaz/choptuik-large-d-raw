# Stops of the lift runs, sourced by run_lift384.sh from the hp folder (t5's hc 2026-12-12 20:52 UTC).
# lift_stops N JSONL CKPT: after a call that did not converge. Prints the reason and returns 1 on a stop, else returns 0.
#  - a call N >= 3 that cut |F| by less than 100 (|F| before / |F| after, from the last two rows of JSONL);
#  - the iterate's bands (p1_bands.py on CKPT): .9-.95 or .95-1 at 1e-1 or more, or .8-.9 at 5e-1 or more. The converged states carry
#    about 1.3e-1 in .8-.9 by themselves; the failed D 3.0184 iterate read 1.0, 1.5 and 1.6.
lift_stops() {
  local N=$1 JL=$2 CK=$3 c B b1 b2 b3
  [ -f "$CK" ] || { echo "no checkpoint $CK"; return 1; }
  if [ "$N" -ge 3 ]; then
    c=$(python3 -c "
import json
L=[json.loads(l) for l in open('$JL')]
print('%.3g' % (L[-2]['F'] / L[-1]['F']))") || { echo "call $N: the cut could not be read"; return 1; }
    awk -v c="$c" 'BEGIN{exit !(c < 100)}' && { echo "call $N cut |F| by $c, under 100"; return 1; }
  fi
  B=$(python3 "$(dirname "${BASH_SOURCE[0]}")/p1_bands.py" . "$CK" | tail -1 | awk -F'|' '{print $6, $7, $8}')
  read -r b1 b2 b3 <<< "$B"
  [ -n "$b3" ] || { echo "call $N: the bands could not be read"; return 1; }
  awk -v a="$b1" -v b="$b2" -v c="$b3" 'BEGIN{exit !(b >= 0.1 || c >= 0.1 || a >= 0.5)}' \
    && { echo "call $N bands .8-.9 $b1, .9-.95 $b2, .95-1 $b3: over the limits"; return 1; }
  return 0
}
