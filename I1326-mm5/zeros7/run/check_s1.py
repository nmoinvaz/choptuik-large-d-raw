"""Step 1's known points. (a) r1 of the M = 3 grid point (3.770, 1.130) retuned here against the sprite's, to 1e-7
relative. (b) the M = 5 locate of the second zero against I1272-mac-mp/m5/zero.json, to 1e-6 in A and w.
--mutate=ref moves both references (by 1e-5) and must fail (exit 1)."""
import json, os, sys

H = os.path.expanduser("~/Source")
OUT = H + "/out-1326y/s1"
m = "--mutate=ref" in sys.argv
r = json.load(open(OUT + "/g3point.json"))["r1"]
for line in open(H + "/in-1326y/I1326-sprite/g3known/k_grid.jsonl"):
    g = json.loads(line)
    if (g["A"], g["w"]) == ("3.770", "1.130"):
        s = g["r1"]
z, b = complex(*map(float, r)), complex(*map(float, s)) * (1 + 1e-5 * m)
rel = abs(z - b) / abs(b)
last = json.loads(open(OUT + "/m5loc/locate.jsonl").read().split("\n")[-2])
ref = [float(x) for x in json.load(open(OUT + "/stored_m5_zero.json"))["zero"][:2]]
ref = [ref[0] + 1e-5 * m, ref[1]]
d = max(abs(last["A"] - ref[0]), abs(last["w"] - ref[1]))
print(f"(a) r1 here {z!r}, sprite {b!r}: relative difference {rel:.1e} (bar 1e-7) {'PASS' if rel <= 1e-7 else 'FAIL'}")
print(f"(b) M = 5 locate ({last['A']:.9f}, {last['w']:.9f}), stored ({ref[0]:.9f}, {ref[1]:.9f}): {d:.1e} (bar 1e-6) "
      f"{'PASS' if d <= 1e-6 else 'FAIL'}")
sys.exit(0 if rel <= 1e-7 and d <= 1e-6 else 1)
