"""the three libm values that feed stored outputs of b5_bounds.py and b7_ift.py (#1158): math.cos(0.3) of b5_bounds
(ln_n0_domain, n0exp) and math.log(C7) of b7_ift (lnC7). Each is compared with the correctly rounded value (mpmath, 60 digits)
and with the stored number; the neighbour of one ulp below is the control: it must change the stored number (the neighbour above does not, the division
absorbs it: libm_check_first_version.txt assumed both would).
run: python3 libm_check.py <solver/proof dir>"""
import json, math, os, sys
import mpmath as mp
mp.mp.dps = 60
P = sys.argv[1]

def rnd(x):                       # correctly rounded double of an mp value
    return float(x)

fails = 0
def ok(name, cond, must=True):
    global fails
    good = (cond == must)
    fails += not good
    print(("ok   " if good else "FAIL ") + name)

bb = json.load(open(os.path.join(P, "b5_bounds_k0.3_Z0.0085.json")))
bb = bb[0] if isinstance(bb, list) else bb
kappa, Z, k1 = bb["kappa"], bb["Z"], 0.6
c_libm = math.cos(kappa)
c_exact = rnd(mp.cos(mp.mpf(kappa)))
print(f"cos({kappa!r}): math {c_libm!r}, correctly rounded {c_exact!r}")
ok("math.cos(kappa) is the correctly rounded value", c_libm == c_exact)
for nm in ("ln_n0_domain", "n0exp"):
    stored = bb[nm]
    ok(f"stored {nm} = kappa1 / (Z * cos): {stored!r} equals the formula with the libm value", k1 / (Z * c_libm) == stored)
    ok(f"stored {nm} equals the formula with the correctly rounded value", k1 / (Z * c_exact) == stored)
    up, dn = math.nextafter(c_exact, 2.0), math.nextafter(c_exact, 0.0)
    print(f"  {nm}: cos one ulp up -> {k1 / (Z * up)!r}, down -> {k1 / (Z * dn)!r}")
    print(f"  {nm}: one ulp up is absorbed by the division: {k1 / (Z * up) == stored}")   # measured, not a control
    ok(f"control: cos one ulp down changes {nm}", k1 / (Z * dn) == stored, must=False)

b7 = json.load(open(os.path.join(P, "b7_ift.json")))
b7 = b7[0] if isinstance(b7, list) else b7
C7, st = b7["C7"], b7["lnC7"]
l_libm, l_exact = math.log(C7), rnd(mp.log(mp.mpf(C7)))
print(f"log(C7 = {C7!r}): math {l_libm!r}, correctly rounded {l_exact!r}, stored {st!r}")
ok("math.log(C7) is the correctly rounded value", l_libm == l_exact)
ok("stored lnC7 equals math.log(C7)", st == l_libm)
ok("control: the neighbour of one ulp is not the stored lnC7", math.nextafter(l_exact, 1e9) == st, must=False)
print("PASS" if not fails else f"{fails} FAIL")
sys.exit(1 if fails else 0)
