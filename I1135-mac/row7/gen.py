"""Generate the remainders Q3, Q4 of the fast-mode expansion for lean/DSS/Proposition3.lean (#1135, row 7).

h^2 * lin3 = T30 + h^2 T31 + h^4 Q3, with h = eps^(1/2) = n^(-1/2); lin3 is the Gateaux derivative of E3 computed here
from E3 itself, so the script also checks the hand-written lin3, T30 and T31 of the Lean file.
"""
import sys
import sympy as sp

names = "x w dPhi Pb Pbx Pbt Mb Mbx Mbt Bb G1 Cb A Ax At B Bx Bt a1 a1x a1t b1 b1x b1t a2 a2x a2t b2 b2x b2t be ga"
S = dict(zip(names.split(), sp.symbols(names)))
globals().update(S)
h, t = sp.symbols("h t")
n = 1 / h**2


def E3(n, x, w, p, px, pt, m, mx, mt, b, c):
    return x * (x - c) * px + w * x * pt - (n - 1) * c * (b - 1) * p + c * p - n / 2 * c * (p + m)


def E4(n, x, w, p, px, pt, m, mx, mt, b, c):
    return x * (x + c) * mx + w * x * mt + (n - 1) * c * (b - 1) * m - c * m + n / 2 * c * (p + m)


def lin3(n, x, w, u, d):  # the Lean file's lin3, written out by hand
    p, px, pt, m, mx, mt, b, c = u
    dp, dpx, dpt, dm, dmx, dmt, db, dc = d
    return (x * (x - c) * dpx - x * dc * px + w * x * dpt - (n - 1) * (dc * (b - 1) + c * db) * p
            - (n - 1) * c * (b - 1) * dp + dc * p + c * dp - n / 2 * dc * (p + m) - n / 2 * c * (dp + dm))


def lin4(n, x, w, u, d):
    p, px, pt, m, mx, mt, b, c = u
    dp, dpx, dpt, dm, dmx, dmt, db, dc = d
    return (x * (x + c) * dmx + x * dc * mx + w * x * dmt + (n - 1) * (dc * (b - 1) + c * db) * m
            + (n - 1) * c * (b - 1) * dm - dc * m - c * dm + n / 2 * dc * (p + m) + n / 2 * c * (dp + dm))


bg = [h * Pb, h * Pbx, h * Pbt, h * Mb, h * Mbx, h * Mbt, 1 + h**4 * Bb, 1 - h**2 * G1 + h**4 * Cb]
dp_ = A + h**2 * a1 + h**4 * a2
dm_ = B + h**2 * b1 + h**4 * b2
pert = [dp_, -n * dPhi * dp_ + Ax + h**2 * a1x + h**4 * a2x, At + h**2 * a1t + h**4 * a2t,
        dm_, -n * dPhi * dm_ + Bx + h**2 * b1x + h**4 * b2x, Bt + h**2 * b1t + h**4 * b2t, h**3 * be, h**3 * ga]

T30 = -x * (x - 1) * dPhi * A - (A + B) / 2
T40 = -x * (x + 1) * dPhi * B + (A + B) / 2
T31 = (-x * (x - 1) * dPhi * a1 - (a1 + b1) / 2 - x * G1 * dPhi * A + x * (x - 1) * Ax + w * x * At + A
       + G1 * (A + B) / 2)
T41 = (-x * (x + 1) * dPhi * b1 + (a1 + b1) / 2 + x * G1 * dPhi * B + x * (x + 1) * Bx + w * x * Bt - B
       - G1 * (A + B) / 2)

ok = True
out = {}
for name, E, L, T0, T1 in (("3", E3, lin3, T30, T31), ("4", E4, lin4, T40, T41)):
    line = [u + t * d for u, d in zip(bg, pert)]
    gat = sp.diff(E(n, x, w, *line), t).subs(t, 0)
    hand = L(n, x, w, bg, pert)
    d = sp.simplify(sp.expand(gat - hand))
    print(f"lin{name} equals the Gateaux derivative of E{name}:", d == 0)
    ok &= d == 0
    f = sp.expand(h**2 * hand)
    P = sp.Poly(f, h)
    deg = P.degree()
    c = [sp.expand(P.coeff_monomial(h**k)) for k in range(deg + 1)]
    for k, want in ((0, T0), (1, 0), (2, T1), (3, 0)):
        good = sp.expand(c[k] - want) == 0
        print(f"E{name} h^{k} coefficient as written:", good)
        ok &= good
    Q = sum(c[k] * h**(k - 4) for k in range(4, deg + 1))
    rest = sp.expand(f - (T0 + h**2 * T1 + h**4 * Q))
    print(f"E{name} identity f = T0 + h^2 T1 + h^4 Q:", rest == 0, "degree", deg)
    ok &= rest == 0
    out[name] = (Q, deg)

syms = [S[k] for k in names.split()]


def lean_term(coef, mono):
    fac = []
    for s, e in zip(syms + [h], mono):
        if e == 0:
            continue
        nm = "h" if s == h else f"J.{s}"
        fac.append(nm if e == 1 else f"{nm} ^ {e}")
    p, q = coef.p, coef.q
    sign = "-" if p < 0 else "+"
    p = abs(p)
    num = f"{p}" if q == 1 else f"({p} / {q})"
    body = " * ".join(fac)
    if not fac:
        return sign, num
    return sign, (body if (p == 1 and q == 1) else f"{num} * {body}")


def lean_parts(expr):
    P = sp.Poly(expr, *syms)
    return [lean_term(sp.Rational(coef), mono + (0,)) for mono, coef in P.terms()]


def lean_poly(expr, indent=4, width=120):
    """Q as a sum over even k of h^k * (polynomial in the jet), wrapped only between terms."""
    P = sp.Poly(sp.expand(expr), h)
    lines, cur, nterms, first = [], " " * indent, 0, True
    for (k,), ck in sorted(P.terms()):
        assert k % 2 == 0, k
        parts = lean_parts(ck)
        nterms += len(parts)
        head = "" if k == 0 else f"h ^ {k} * ("
        tail = "" if k == 0 else ")"
        toks = []
        for i, (sgn, txt) in enumerate(parts):
            if i == 0:
                toks.append(("-" if sgn == "-" else "") + txt)
            else:
                toks.append(f"{sgn} {txt}")
        toks[0] = head + toks[0]
        toks[-1] = toks[-1] + tail
        if not first:
            toks[0] = "+ " + toks[0]
            lines.append(cur.rstrip())
            cur = " " * indent
        first = False
        for tk in toks:
            add = tk if cur.strip() == "" else " " + tk
            if len(cur) + len(add) > width:
                lines.append(cur.rstrip())
                cur = " " * indent + tk
            else:
                cur += add
    lines.append(cur)
    return "\n".join(lines), nterms


with open(sys.argv[1], "w") as fh:
    for name in ("3", "4"):
        Q, deg = out[name]
        s, k = lean_poly(Q)
        print(f"Q{name}: {k} terms, h-degree {deg - 4}")
        fh.write(f"/-- The remainder of `E{name}`: h²·lin{name} = T{name}0 + h²·T{name}1 + h⁴·Q{name}. Generated by "
                 f"gen.py (raw I1135-mac/row7). -/\n")
        fh.write(f"def Q{name} (J : FastJet) (h : ℝ) : ℝ :=\n{s}\n\n")
print("all checks:", ok)
sys.exit(0 if ok else 1)
