set -e
. $HOME/Source/out-1326y/run/env.sh
T tune $N3 --A=3.770 --w=1.130 --from=$IN/seed/z2b.json --out=$OUT/s1/g3point.json --log=$OUT/s1/g3point.log
$PY -I - <<'P'
import json, os
a = json.load(open(os.environ["OUT"] + "/s1/g3point.json"))["r1"]
for line in open(os.environ["IN"] + "/g3known/k_grid.jsonl"):
    r = json.loads(line)
    if (r["A"], r["w"]) == ("3.770", "1.130"):
        b = r["r1"]
za, zb = complex(*map(float, a)), complex(*map(float, b))
rel = abs(za - zb) / abs(zb)
print(f"r1 here {za!r}\nr1 sprite {zb!r}\nrelative difference {rel:.3e}; bar 1e-7: {'PASS' if rel < 1e-7 else 'FAIL'}")
P
