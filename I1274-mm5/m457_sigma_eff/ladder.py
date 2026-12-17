# m457 scale ladder: sigma_lin(e) = |F(z + e w)| / (e |w|max) and the pre-registered reading (README addendum); no solver run
# usage: ladder.py <dir>      ladder.py --selftest
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verdict import read_F, band, BOT, TOP

FLOOR = 2.745e-28


def classify(rows):
    """rows: list of (e, F, wmax) with e descending. Returns (verdict, sigma)."""
    s = [(e, F / (e * w), F) for e, F, w in rows]
    for (e1, a, F1), (e2, b, F2) in zip(s, s[1:]):
        if min(F1, F2) > 100 * FLOOR and abs(a - b) <= 0.3 * max(a, b):
            return f"linear between e={e1:g} and e={e2:g}, sigma_lin {b:.3e}, band {band(b)}", b
    ok = [(e, a) for e, a, F in s if F > 100 * FLOOR]
    if not ok: return "no e above the noise floor", None
    e, a = ok[-1]
    return f"no linear plateau; sigma_lin at the smallest e={e:g} above the floor is {a:.3e} (upper bound only), band {band(a)}", a


def selftest():
    w = 1.5e-2
    es = [1, 1e-1, 1e-2, 1e-3, 1e-4]
    lin = [(e, 3e-5 * e * w + FLOOR, w) for e in es]
    quad = [(e, 3.5e-2 * (e * w) ** 2 + FLOOR, w) for e in es]
    null = [(e, FLOOR * (1 + 0.01 * e), w) for e in es]
    bad = 0
    for name, rows, want in (("linear", lin, "linear"), ("quadratic", quad, "no linear plateau"), ("null", null, "no e above")):
        v, _ = classify(rows)
        hit = want in v
        print("pass" if hit else "FAIL", name, "|", v)
        bad += not hit
    return bad


if __name__ == "__main__":
    if sys.argv[1] == "--selftest": sys.exit(selftest())
    d = sys.argv[1]
    for tag, base, wmax in (("w late", "z_wlate", 1.5239e-02), ("w late without p1", "z_wlate_nop1", 5.8798e-06)):
        rows = []
        for e, suf in ((1, ""), (1e-1, "_e1"), (1e-2, "_e2"), (1e-3, "_e3"), (1e-4, "_e4")):
            p = f"{d}/chk_{base}{suf}.log"
            F = read_F(p) if os.path.exists(p) else None
            if F is not None: rows.append((e, F, wmax))
        print(tag)
        for e, F, w in rows: print(f"  e {e:<7g} |F| {F:.3e}  sigma_lin {F / (e * w):.3e}")
        if len(rows) >= 2:
            v, _ = classify(rows)
            print("  ->", v)
