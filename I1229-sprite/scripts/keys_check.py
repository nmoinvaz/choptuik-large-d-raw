"""K1-K4 and control K of REPORT.md (#1229): the keys of track_c.load_real, patched against unpatched.
usage: keys_check.py PATCHED_hp_dir BASE_hp_dir
"""
import importlib.util
import os
import sys
from collections import Counter
from decimal import Decimal
from fractions import Fraction

P, B = (os.path.abspath(a) for a in sys.argv[1:3])
sys.argv = [sys.argv[0]]                         # track_c parses sys.argv[2:] at import: no options
import mpmath as mp  # noqa: E402


def load(hp, name):
    sys.path.insert(0, hp)
    spec = importlib.util.spec_from_file_location(name, os.path.join(hp, "track_c.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    sys.path.pop(0)
    return m


Tb = load(B, "track_c_base")
Tp = load(P, "track_c_patched")
dd_parts = sys.modules["dd_parts"]
rows = [r for r in Tp.table_rows() if dd_parts.in_series(r, Tp.DMAX + 1e-9)]
res = []


def rule(name, ok, msg):
    res.append(ok)
    print(f"{name}: {'PASS' if ok else 'FAIL'}  {msg}")


old = Tb.load_real()
new = Tp.load_real()
# K1
bad1 = []
for r in rows:
    if r["kind"] in ("dd", "qd"):
        k = Tp.row_key(r)
        if not (type(k) is float and k == float(r["D"])):
            bad1.append((r["D"], "key != float(D)"))
        if k != round(float(r["D"]), 6):
            bad1.append((r["D"], f"differs from the old key {round(float(r['D']), 6)!r}"))
n1 = sum(r["kind"] in ("dd", "qd") for r in rows)
rule("K1", not bad1, f"{n1} dd and qd rows (before the dd clean): key == float(D string) and == old key; deviations: {bad1[:5]}")
# K2
mp.mp.dps = 60
bad2 = []
chain = [r for r in rows if r["kind"] == "chain_fit"]
for r in chain:
    k = Tp.row_key(r)
    s = r["D"]
    x = Tp.exact(k)
    xf = Fraction(Decimal(s))
    err = abs(mp.mpf(xf.numerator) / xf.denominator - x)
    if not (isinstance(k, Tp.DX) and k.s == s and float(k) == float(s) and err < mp.mpf("1e-55")):
        bad2.append((s, "DX/str/double/decimal"))
rule("K2", not bad2, f"{len(chain)} chain_fit rows: DX key, string kept, exact() = the decimal to 1e-55; deviations: {bad2[:5]}")
# K3
moved = [r for r in chain if round(float(r["D"]), 6) != float(r["D"])]
new_only = sorted(set(new) - set(old))
old_only = sorted(set(old) - set(new))
exp_new = sorted(float(r["D"]) for r in moved)
exp_old = sorted(round(float(r["D"]), 6) for r in moved)
rule("K3", new_only == exp_new and old_only == exp_old and len(moved) == 12,
     f"{len(moved)} chain_fit rows have round(float(D),6) != float(D); keys only in new: {len(new_only)}, only in old: {len(old_only)}; "
     f"both lists equal the expected ones: {new_only == exp_new and old_only == exp_old}")
# K4
kc = lambda d: Counter(v[2] for v in d.values())  # noqa: E731
rule("K4", kc(old) == kc(new) and len(old) == len(new), f"rows per kind old {dict(kc(old))}, new {dict(kc(new))}; keys {len(old)} / {len(new)}")
# control K
Tp.args["mutate"] = "round6"
mut = Tp.load_real()
Tp.args["mutate"] = ""
same = sorted(mut) == sorted(old)
print(f"control K (--mutate=round6): keys equal the old keys: {same}  -> K3 on them would "
      f"{'FAIL (the check can fail: PASS)' if sorted(set(mut) - set(old)) == [] else 'pass (the control FAILS)'}")
res.append(same)
# the 12 rows with their pull, for the choice of the control's row
print("\nthe moved chain_fit rows: D string, old key, shift (decimal - old key), Delta, err, slope, z = slope*shift/err")
allr = sorted(((Fraction(Decimal(r["D"])), r) for r in rows), key=lambda t: t[0])
out = []
for r in moved:
    x = Fraction(Decimal(r["D"]))
    below = [t for t in allr if t[0] <= x - Fraction(1, 2)]
    above = [t for t in allr if t[0] >= x + Fraction(1, 2)]
    if above:
        lo, hi = below[-1], above[0]
    else:                                         # the top of the series: a one-sided secant from the two rows below
        lo, hi = below[-2], below[-1]
    f = lambda t: mp.mpf(dd_parts.total(t[1])) if True else 0  # noqa: E731
    slope = (f(hi) - f(lo)) / (mp.mpf(hi[0].numerator) / hi[0].denominator - mp.mpf(lo[0].numerator) / lo[0].denominator)
    shift = Fraction(Decimal(r["D"])) - Fraction(repr(round(float(r["D"]), 6)))
    sh = mp.mpf(shift.numerator) / shift.denominator
    err = max(float(r["err"]), 1e-16)
    z = float(slope * sh) / err
    out.append((abs(z), r["D"], round(float(r["D"]), 6), float(sh), float(dd_parts.total(r)), err, float(slope), z))
for t in sorted(out, key=lambda t: t[1]):
    print("  %-18s old %-12r shift %+.2e  Delta %.15f  err %.2e  slope %+.3e  z %+.3f" % (t[1], t[2], t[3], t[4], t[5], t[6], t[7]))
best = max(out)
print("largest |z|: D", best[1], "z %+.3f" % best[7])
sys.exit(0 if all(res) else 1)
