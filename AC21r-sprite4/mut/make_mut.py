"""Make a copy of implosion_r_enclose.py with my own mutation hooks (env MYMUT="name=factor,name=factor")."""
import re, sys
src = open('REVIEW_CHECKOUT/solver/proof/implosion_r_enclose.py').read()
n_rep = 0
def rep(old, new, count=1):
    global src, n_rep
    assert src.count(old) == count, (old, src.count(old))
    src = src.replace(old, new); n_rep += 1

rep("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = 'REVIEW_CHECKOUT/solver/proof'")
rep("MUT = set()\n", '''MUT = set()
_MY = {}
for _kv in filter(None, os.environ.get("MYMUT", "").split(",")):
    _k, _v = _kv.split("=")
    _MY[_k] = Fraction(_v)


def myf(name):
    """my mutation factor as arb (1 when unset)"""
    return arb(_MY[name].numerator) / _MY[name].denominator if name in _MY else arb(1)


def myset(name):
    return name in _MY
''')
# ---- compute_bounds hooks
rep("        Enorm = mut(\"enorm_x01\", Enorm, Fraction(1, 10))\n", "        Enorm = mut(\"enorm_x01\", Enorm, Fraction(1, 10))\n        Enorm = Enorm * myf(\"E\")\n")
rep("        for j in range(NT + 1, max(len(Ec[0]), len(Ec[1]))):\n            Rp = Rp * R\n",
    "        for j in range(NT + 1, max(len(Ec[0]), len(Ec[1]))):\n            Rp = Rp * R\n            if myset(\"Eskip\") and j == NT + 1:\n                continue\n")
rep("        n1, n2 = n1.upper(), n2.upper()\n", "        n1, n2 = n1.upper() * myf(\"n\"), n2.upper() * myf(\"n\")\n")
rep("        if \"jnorm_drop\" in MUT:\n            JN = arb(0)\n", "        if \"jnorm_drop\" in MUT:\n            JN = arb(0)\n        JN = JN * myf(\"JN\")\n")
rep("        eps0 = Mtail * Enorm\n", "        Mtail = Mtail * myf(\"M\")\n        eps0 = Mtail * Enorm\n")
rep("        delta = eps0 if \"delta_x1\" in MUT else 2 * eps0\n", "        delta = eps0 if \"delta_x1\" in MUT else 2 * eps0\n        delta = delta * myf(\"delta\")\n")
rep("        Lth = mut(\"lip_x01\", Lth, Fraction(1, 10))\n", "        Lth = mut(\"lip_x01\", Lth, Fraction(1, 10))\n        Lth = Lth * myf(\"L\")\n")
# ---- series radius for the slow side (norm weight) vs evaluation point
rep("    m1 = side_s(model, r, P.NT_s, abs(u_m), P.th_s, bounds=bounds)\n", "    m1 = side_s(model, r, P.NT_s, abs(u_m) * myf(\"R\"), P.th_s, bounds=bounds)\n")
rep("    m0 = side_0(model, r, P.NT_0, Rs, P.th_0, bounds=bounds)\n    return m1, m0, u_m\n", "    m0 = side_0(model, r, P.NT_0, Rs * myf(\"R0\"), P.th_0, bounds=bounds)\n    return m1, m0, u_m\n")
# ---- remainder_B hooks
rep("    B1 = b0[\"delta1\"] + b1[\"delta1\"] / (qmin * (qmin - b1[\"delta1\"]))\n",
    "    B1 = b0[\"delta1\"] * myf(\"B1p\") + myf(\"q\") * b1[\"delta1\"] * myf(\"B1s\") / (qmin * (qmin - b1[\"delta1\"]))\n")
rep("    B2 = b0[\"delta2\"] + b1[\"delta2\"]\n    return B1.upper(), B2.upper()\n",
    "    B2 = b0[\"delta2\"] * myf(\"B2p\") + b1[\"delta2\"] * myf(\"B2s\")\n    return (B1 * myf(\"B\")).upper(), (B2 * myf(\"B\")).upper()\n")
# ---- Krawczyk hooks
rep("    I2 = arb_mat(2, 2, [1, 0, 0, 1])\n", "    JZ = Jc + (JZ - Jc) * myf(\"JZ\") if myset(\"JZ\") else JZ\n    I2 = arb_mat(2, 2, [1, 0, 0, 1])\n")
rep("+ (I2 - A * JZ) * dz + A * Bv\n", "+ (I2 - A * JZ) * dz + A * Bv * myf(\"AB\")\n")
# ---- dual-number rules
rep("        return D(sv, s.d / (2 * sv))\n", "        return D(sv, s.d / (2 * sv) * myf(\"dsqrt\"))\n")
rep("        return D(s.v - o.v, s.d - o.d)\n", "        return D(s.v - o.v, s.d - o.d * myf(\"dsub\"))\n")
rep("        return D(s.v + o.v, s.d + o.d)\n", "        return D(s.v + o.v, s.d + o.d * myf(\"dadd\"))\n")
rep("        return D(s.v * o.v, s.v * o.d + s.d * o.v)\n    __rmul__ = __mul__\n", "        return D(s.v * o.v, s.v * o.d * myf(\"dmul2\") + s.d * o.v)\n    __rmul__ = __mul__\n")
rep("            jj = 1 if \"dat_j\" in MUT else (k + 1)\n", "            jj = 1 if \"dat_j\" in MUT else (k + 1)\n            jj = jj * myf(\"dat\")\n")
open('REVIEW_OUT/mut/enclose_mut.py', 'w').write(src)
print("hooks applied:", n_rep)
