import json, sys
from decimal import Decimal
from fractions import Fraction
from flint import acb, arb, ctx
ctx.prec = 250
mine, theirs = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
rm, rt = Fraction(*mine["rho"]), Fraction(theirs["rho"]); g = arb((rm / rt).numerator) / (rm / rt).denominator
S, M = mine["S"], (len(mine["Yre"][0]) - 1) // 2
A = {(j, m - M): acb(arb(int(a)), arb(int(b))) / arb(2) ** S for j, (p, q) in enumerate(zip(mine["Yre"], mine["Yim"])) for m, (a, b) in enumerate(zip(p, q)) if int(a) or int(b)}
T = {(v[0], v[1]): acb(arb(v[2]) + (v[4] if len(v) > 4 else 0), arb(v[3]) + (v[5] if len(v) > 4 else 0)).mid() * g ** v[0] for v in theirs["Y"]}
Z = acb(0); R = {(j, m): (T.get((j, m), Z) + T.get((j, -m), Z).conjugate()) / 2 for j, m in T if m % 2}
a = (R[0, 1] - R[0, 1].conjugate()) / 2; R[0, 1], R[0, -1] = a, -a
dY = sum((abs(A.get(k, Z) - R.get(k, Z)) for k in set(A) | set(R)), arb(0))
dw = abs(arb(int(mine["w"])) / arb(2) ** S - arb(Decimal(theirs["omega"]).__str__()))
print(f"rho {rm}: |Y_theirs - Y_mine| {float(dY.abs_upper()):.3e}  |w_theirs - w_mine| {float(dw.abs_upper()):.3e}")
