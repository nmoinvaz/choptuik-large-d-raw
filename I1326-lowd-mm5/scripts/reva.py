"""reva.py IN OUT M J A [powers=150]: a double-double state at another a (and fewer harmonics), re-expanded exactly from its first powers.
v = u/(u+a0) in terms of w = u/(u+a1) is v = w r/(1 - w (1 - r)), r = a1/a0"""
import sys
from flint import arb, arb_series, ctx
p, o, M, J, a1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
top = int(sys.argv[6]) if len(sys.argv) > 6 else 150
ctx.prec = 700
t = open(p).read().split(); M0, J0, a0 = int(t[0]), int(t[1]), t[2]; K0, K = (M0 + 1) // 2, (M + 1) // 2
top = min(top, J0, J); n0 = 4 * K0
r = arb(a1) / arb(a0)
ctx.cap = top + 1
v = arb_series([0, r]) / arb_series([1, r - 1])
pw, pows = arb_series([1]), []
for k in range(top + 1): pows.append([pw[i] for i in range(top + 1)]); pw = pw * v
out = []
def col(c):
    s = [arb(0)] * (top + 1)
    for k in range(top + 1):
        ck = arb(t[4 + k * n0 + c]).mid()
        for i in range(k, top + 1): s[i] += ck * pows[k][i]
    return s
cols = []
for f in range(2):
    for h in range(K):
        for q in range(2): cols.append(col(f * 2 * K0 + 2 * h + q) if h < K0 else [arb(0)] * (top + 1))
with open(o, "w") as f:
    f.write(f"{M} {J} {a1}\n{t[3]}\n")
    for k in range(J + 1): f.write("\n".join((cols[c][k].mid().str(36, radius=False) if k <= top else "0") for c in range(4 * K)) + "\n")
