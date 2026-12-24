#!/bin/bash
# usage: line3.sh A...: M = 3 points on the line Re(r1 e^{-i th}) = 0: tune at w1, w1 + 0.0005 and the secant w, into
# line3/A<A>_{a,b,c}.json; w1 is read off the two M = 3 zeros (6.281668217, 0.473998343), (7.012253155, 0.502467316)
. "$HOME/Source/out-1326x3/bin/env.sh"
for A in "$@"; do
  w1=$(python3 -I -c "print(f'{0.473998343 + ($A - 6.281668217) * (0.502467316 - 0.473998343) / 0.730584938:.9f}')")
  w2=$(python3 -I -c "print(f'{$w1+0.0005:.9f}')")
  near=$(python3 -I -c "
print(min((abs(float(f.split('/c')[-1].split('_')[0]) - $A), f) for f in __import__('glob').glob('$OUT/m3new/c*_*.json'))[1])")
  p="$OUT/line3/A$A"
  "$OUT/bin/tune.sh" "${p}_a.json" "$A" "$w1" "$near" 3 0.15 --tol=1e-4 --agree=1e-2
  [ -f "${p}_a.json" ] || { echo "no a at $A"; continue; }
  "$OUT/bin/tune.sh" "${p}_b.json" "$A" "$w2" "${p}_a.json" 3 0.15 --tol=1e-4 --agree=1e-2
  w3=$(python3 -I - "${p}_a.json" "${p}_b.json" <<'PY'
import json, sys
a, b = (json.load(open(f)) for f in sys.argv[1:])
za, zb = (complex(float(d["history"][-1]["r1"][0]), float(d["history"][-1]["r1"][1])) for d in (a, b))
wa, wb = float(a["w"]), float(b["w"])
d = (zb - za) / (wb - wa)
print(f"{wa - (za * d.conjugate()).real / abs(d) ** 2:.12f}")
PY
)
  "$OUT/bin/tune.sh" "${p}_c.json" "$A" "$w3" "${p}_b.json" 3 0.15 --tol=1e-4 --agree=1e-2
done
