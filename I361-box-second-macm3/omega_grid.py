"""compare the two certified centres' omega on a grid of e in [0, 1/2000]; --mutate=shift moves the other one by 1e-9"""
import json, sys
from fractions import Fraction
tree = "/Users/nathan/Source/choptuik-361box2/solver/inner_conv/"
sys.path.insert(0, tree)
import nk_box_second as mine
from mpmath import mp, mpf, chebyt
mp.dps = 50
out = "/Users/nathan/Source/out-361box2/"
cen, sha = mine.load_centre(out + "centre.json.gz")
w = [mpf(v) for v in json.load(open(tree + "data/nk_box1.json"))["w"]]
if "--mutate=shift" in sys.argv: w[0] += mpf("1e-9")
recs = [json.load(open(out + f"box/interval_{k}_of_4.json")) for k in range(4)]
r_theirs = mpf("6.14e-13")
worst = (mpf(0),)
for k, rec in enumerate(recs):
    a, b = Fraction(rec["a"]), Fraction(rec["b"]); m, h = (a + b) / 2, (b - a) / 2
    c = mine.shift_poly(cen, 2 * m / mine.BMAX - 1, 2 * h / mine.BMAX, mine.KDEG)["w"]
    for i in range(501):
        t = Fraction(i - 250, 250); e = m + h * t; s = 2 * e / mine.BMAX - 1
        x = sum(mpf(int(v)) * (mpf(t.numerator) / t.denominator) ** j for j, v in enumerate(c)) / mpf(2) ** mine.S
        sm = mpf(s.numerator) / s.denominator
        y = sum(v * chebyt(j, sm) for j, v in enumerate(w))
        d = abs(x - y)
        if d > worst[0]: worst = (d, float(e), rec["rmin"])
d, e, rm = worst
ok = d <= mpf(rm) + r_theirs
print(f"2004 points; largest |omega_mine - omega_theirs| {mp.nstr(d, 3)} at e = {e:.6e}; sum of the radii there {mp.nstr(mpf(rm) + r_theirs, 3)}; centre sha256 {sha[:16]}: {'agree' if ok else 'DISAGREE'}")
sys.exit(0 if ok else 1)
