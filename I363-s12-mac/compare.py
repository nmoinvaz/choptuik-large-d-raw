"""Compare the old failed trials with the five accepted arc steps. Run in this folder."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--mutate", choices=["shift"])
args = parser.parse_args()
old = Path("../I363-circle3-sprite/R12K16/sector_R12_K16_12.jsonl")
source = [json.loads(line) for line in old.read_text().splitlines()]
walk = [json.loads(line) for line in Path("walk.jsonl").read_text().splitlines()]
new = [q for q in walk if "seed" not in q]


def x(q):
    return complex(*q["x"])


def predict(a, b, z, k):
    # Newton divided differences at a,a,b,b.
    left, right = complex(*a["u"][k]), complex(*b["u"][k])
    dl, dr = complex(*a["du"][k]), complex(*b["du"][k])
    d = x(b) - x(a)
    slope = (right - left) / d
    quadratic = (slope - dl) / d
    cubic = (dr + dl - 2 * slope) / (d * d)
    return left + (z - x(a)) * (dl + (z - x(a)) * (quadratic + (z - x(b)) * cubic))


ok = len(new) == 5
prev = source[-1]
for q in new:
    ok &= (q["stage"] == "arc c" and 0 < (x(q) / x(prev)).imag and abs(abs(x(q)) - 12) < 1e-12
           and q["r1"] == prev["r1"] and q["contour"] == prev["contour"]
           and q["ndz"] < 1e-8 and q["guess_err"] <= 3e-3 and q["band"] < 1e-6)
    prev = q
indices = [i for i, q in enumerate(source) if q["stage"] == "fail"][-2:]
ok &= len(indices) == 2
for i, j in zip(indices, [0, 2]):
    trial = source[i]
    root = new[j + int(args.mutate == "shift")]
    z = x(trial)
    gap = abs(z - x(root))
    a, b = [q for q in source[:i] if q["stage"] == "arc c"][-2:]
    error = max(abs(predict(a, b, z, k) / complex(*root["u"][k]) - 1) for k in range(2))
    print(f"target {z} gap {gap:.4g} old predicted relative error {error:.5g} new {root['guess_err']:.5g}")
    ok &= (gap < 1e-12 and trial["contour"] == root["contour"] and trial["r1"] == root["r1"]
           and error > root["guess_err"])
print("PASS" if ok else "FAIL", len(new), "new records")
raise SystemExit(0 if ok else 1)
