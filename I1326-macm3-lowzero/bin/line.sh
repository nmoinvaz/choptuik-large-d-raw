#!/bin/bash
# usage: line.sh A W START: M = 5 tune at (A, W), then at W - f/f' from the two r1 values (secant toward Re(r1 e^{-i th}) = 0)
. "$HOME/Source/out-1326x3/bin/env.sh"
A=$1 w1=$2 start=$3
w2=$(python3 -I -c "print(f'{$w1+0.0005:.9f}')")
"$OUT/bin/tune.sh" "$OUT/line/A${A}_a.json" "$A" "$w1" "$start" 5 0.15 --tol=1e-4 --agree=1e-2
"$OUT/bin/tune.sh" "$OUT/line/A${A}_b.json" "$A" "$w2" "$OUT/line/A${A}_a.json" 5 0.15 --tol=1e-4 --agree=1e-2
w3=$(python3 -I - "$OUT/line/A${A}_a.json" "$OUT/line/A${A}_b.json" <<'PY'
import json, sys
a, b = (json.load(open(f)) for f in sys.argv[1:])
za, zb = (complex(float(d["history"][-1]["r1"][0]), float(d["history"][-1]["r1"][1])) for d in (a, b))
wa, wb = float(a["w"]), float(b["w"])
d = (zb - za) / (wb - wa)
print(f"{wa - (za * d.conjugate()).real / abs(d) ** 2:.12f}")
PY
)
"$OUT/bin/tune.sh" "$OUT/line/A${A}_c.json" "$A" "$w3" "$OUT/line/A${A}_b.json" 5 0.15 --tol=1e-4 --agree=1e-2
