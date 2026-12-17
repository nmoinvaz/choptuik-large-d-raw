#!/usr/bin/env python3
"""Compare a regenerated lemma 6a B (exact format, #381) with a stored one (7a36683 decimal format) in value.

    python3 cmp_B.py PROOF_DIR NEW_B STORED_B

(a) every ball of NEW_B, loaded bit for bit, written in the stored file's encoder (midpoint to int(prec 0.302) + 10
digits, radius to 25, at prec 256, as lemma6_jump_M.py did at ce1f499f) gives the stored strings;
(b) the midpoints as exact rationals: equal; the radii: the stored 25-digit radius against the exact one.
The header keys other than B, X, balls and sec must be equal. Exit 0 only if (a) holds for every ball and the headers match.
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, sys.argv[1])
import lemma6_jump_M as LJ  # noqa: E402
from flint import ctx  # noqa: E402

new_p, old_p = sys.argv[2], sys.argv[3]
ctx.prec = 256
sb, V, X = LJ.load_B(new_p)
nd = V.nrows()
old = json.load(open(old_p))
new = json.load(open(new_p))
hk = sorted((set(old) | set(new)) - {"B", "X", "balls", "sec"})
head = [(k, old.get(k), new.get(k)) for k in hk]
head_ok = all(a == b for _, a, b in head)
for k, a, b in head:
    print(f"header {k}: stored {a!r}, new {b!r} {'equal' if a == b else 'DIFFERENT'}")
n = int(256 * 0.302) + 10


def old_enc(a):
    return [a.mid().str(n, radius=False, more=True), a.rad().str(25, radius=False, more=True)]


balls = [(V[i, j], old["B"][i][j]) for i in range(nd) for j in range(nd)] + [(X[i], old["X"][i]) for i in range(nd)]
tot = same_mid_s = same_rad_s = same_mid_q = 0
worst = Fraction(0)
rad_below = 0
for z, so in balls:
    for a, (ms, rs) in zip((z.real, z.imag), so):
        tot += 1
        em, er = old_enc(a)
        same_mid_s += em == ms
        same_rad_s += er == rs
        mid, rad = LJ.ball_me(a)
        same_mid_q += LJ.frac(mid) == Fraction(ms)
        r_new, r_old = LJ.frac(rad), Fraction(rs)
        if r_new > 0:
            worst = max(worst, abs(r_old / r_new - 1))
        rad_below += r_old < r_new
print(f"{tot} real balls; old-format strings of the new B: midpoints equal {same_mid_s}, radii equal {same_rad_s}")
print(f"midpoints equal as exact rationals {same_mid_q} of {tot}; stored 25-digit radius below the exact one in {rad_below}; "
      f"largest relative gap {float(worst):.3e}")
ok = head_ok and same_mid_s == tot and same_rad_s == tot
print("B IDENTICAL IN VALUE" if ok else "B DIFFERS")
sys.exit(0 if ok else 1)
