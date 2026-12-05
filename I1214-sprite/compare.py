"""#1214 step 4: compare the balances of balances.txt with #1204's heights (stage3.json of raw I1204-dh170 at e148d8ad).
python compare.py [stage3.json]  -> compare.log. Rules: REPORT.md "Comparison with #1204".
Control (can fail): the fit over D 3.045..3.033 of every height must reproduce result.md's laws to 5e-4; the planted
mutation of the relation (Ap = beta + 1/2 instead of beta - 1/2) must be rejected at the same tolerance."""
import json
import sys

import numpy as np

J = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "raw/scripts/stage3.json"))
Ds = J["res"]
log = []


def say(s=""):
    print(s)
    log.append(s)


FIELDS = [("absp", "|p|", 0.3438, 0.3427), ("absm", "|m|", 0.3332, 0.3324), ("am1", "a-1", 0.7869, 0.7851), ("e", "e", 0.6009, 0.6000)]
H = {}
for ch in "HL":
    ds = []
    for f, _, _, _ in FIELDS:
        ds.append([m["h"] for m in J["res"][ch][f]["meas"]])
    H[ch] = np.array(ds)
# D lists: from the log lines (descending D) of each chain
Dl = {"H": [3.2, 3.15, 3.1, 3.075, 3.05, 3.045, 3.0425, 3.038, 3.036, 3.033],
      "L": [3.2, 3.15, 3.1, 3.075, 3.05, 3.045, 3.0425, 3.04, 3.03875, 3.035, 3.0325, 3.031]}
assert all(H[c].shape[1] == len(Dl[c]) for c in "HL"), (H["H"].shape, H["L"].shape)
ok = True
res = {}
for ch in "HL":
    D = np.array(Dl[ch]); eps = D - 3
    say("== chain %sX: heights, local pair slopes d ln h / d ln eps" % ch)
    say("   %-8s %-8s %s" % ("D", "eps", "  ".join("%-9s" % n for _, n, _, _ in FIELDS)))
    for i in range(len(D)):
        say("   %-8.5f %-8.5f %s" % (D[i], eps[i], "  ".join("%-9.4f" % H[ch][j, i] for j in range(4))))
    sl = np.diff(np.log(H[ch]), axis=1) / np.diff(np.log(eps))
    mid = np.sqrt(eps[1:] * eps[:-1])
    say("   local pair slopes (negative of the exponent), at the geometric-mean eps:")
    for i in range(sl.shape[1]):
        say("   eps %-8.5f %s" % (mid[i], "  ".join("%-9.4f" % -sl[j, i] for j in range(4))))
    sel = D <= 3.0451   # the laws_low window of stage3.py: every D from 3.045 down (HX to 3.033, LX to 3.031)
    ex = [-np.polyfit(np.log(eps[sel]), np.log(H[ch][j, sel]), 1)[0] for j in range(4)]
    say("   fit over eps 0.045..0.033 (D 3.045..3.033): " + "  ".join("%s %.4f" % (n, x) for (_, n, _, _), x in zip(FIELDS, ex)))
    want = [f[2] if ch == "H" else f[3] for f in FIELDS]
    good = all(abs(x - w) <= 5e-4 for x, w in zip(ex, want))
    say("   control: reproduces result.md's laws (%s) to 5e-4: %s" % (", ".join("%.4f" % w for w in want), "PASS" if good else "FAIL"))
    ok &= good
    drift = [np.ptp(-sl[j, -3:]) for j in range(4)]
    say("   drift = max - min of the last three pair slopes: " + "  ".join("%s %.4f" % (n[1], d) for n, d in zip(FIELDS, drift)))
    res[ch] = dict(ex=ex, drift=drift, last3=(-sl[:, -3:]).tolist(), first=(-sl[:, 0]).tolist(), sl=(-sl).tolist(), D=D.tolist())
    say()

# ---- comparison with the balances (HX chain; LX in the same columns)
for ch in "HL":
    r = res[ch]
    Ap, Am, be, de = r["ex"][0], r["ex"][1], r["ex"][2], r["ex"][3]
    tol = [max(0.004, d) for d in r["drift"]]
    tAp, tAm, tbe, tde = tol
    say("== chain %sX comparison. exponents (Ap, Am, beta, delta) = %.4f %.4f %.4f %.4f; tol = max(0.004, drift) = %.4f %.4f %.4f %.4f" % ((ch, Ap, Am, be, de) + tuple(tol)))
    # (name, residual, weights of the exponents in it): tol = sum w_i tol_i, spread-only tol = 0.004 sum w_i
    rows = [
        ("B1/B3 (p>=m): Ap = beta - 1/2", Ap - (be - 0.5), [(1, tAp), (1, tbe)]),
        ("B1/B3/B5 (m>=p): Am = beta - 1/2", Am - (be - 0.5), [(1, tAm), (1, tbe)]),
        ("a-equation: delta = 2 beta - 1", de - (2 * be - 1), [(1, tde), (2, tbe)]),
        ("identity e >= p^2: delta = 2 max(Ap, Am) (no balance needed)", de - 2 * max(Ap, Am), [(1, tde), (2, tAp if Ap >= Am else tAm)]),
        ("mutated relation (control): Ap = beta + 1/2", Ap - (be + 0.5), [(1, tAp), (1, tbe)]),
    ]
    out_rows = []
    for name, d, w in rows:
        t = sum(c * tt for c, tt in w)
        t0 = 0.004 * sum(c for c, _ in w)
        say("   %-62s residual %+.4f | tol(drift) %.4f -> %s | tol(spread) %.4f -> %s" % (name, d, t, "WITHIN" if abs(d) <= t else "outside", t0, "WITHIN" if abs(d) <= t0 else "outside"))
        out_rows.append((name, d, t, t0))
    say()
    res[ch]["rows"] = out_rows
say("== residual trend of each relation against eps (local pair slopes; HX chain): is a relation approached or left as eps falls?")
sl = np.array(res["H"]["sl"])      # exponents (negative slope), rows |p|, |m|, a-1, e
mid = np.sqrt((np.array(Dl["H"][1:]) - 3) * (np.array(Dl["H"][:-1]) - 3))
say("   eps(mid)    " + "  ".join("%7.4f" % x for x in mid))
for name, f in (("Ap - (beta - 1/2)", lambda s_: s_[0] - (s_[2] - 0.5)), ("Am - (beta - 1/2)", lambda s_: s_[1] - (s_[2] - 0.5)),
                ("delta - (2 beta - 1)", lambda s_: s_[3] - (2 * s_[2] - 1)), ("delta - 2 Ap", lambda s_: s_[3] - 2 * s_[0]),
                ("delta - 2 Am", lambda s_: s_[3] - 2 * s_[1])):
    v = [f(sl[:, i]) for i in range(sl.shape[1])]
    say("   %-22s" % name + "  ".join("%+7.4f" % x for x in v) + "   | last 3 increments " + " ".join("%+.4f" % (v[i] - v[i - 1]) for i in (-3, -2, -1)))
say()
# identity e >= p^2 at every D
say("== identity check e_max >= p_max^2 and e_max >= m_max^2 (pointwise e = p^2 + m^2 >= p^2), HX chain")
for i, D in enumerate(Dl["H"]):
    p, m, e = H["H"][0, i], H["H"][1, i], H["H"][3, i]
    say("   D %-8.5f e_max %.4f  p_max^2 %.4f  m_max^2 %.4f  e_max/p_max^2 %.4f  e_max/(p_max^2+m_max^2) %.4f" % (D, e, p * p, m * m, e / (p * p), e / (p * p + m * m)))
eps = np.array(Dl["H"]) - 3
rat = np.array([H["H"][3, i] / H["H"][0, i] ** 2 for i in range(len(eps))])
sel = (np.array(Dl["H"]) <= 3.0451)
sl = np.polyfit(np.log(eps[sel]), np.log(rat[sel]), 1)[0]
say("   e_max/p_max^2 ~ eps^%.4f over eps 0.045..0.033; it falls to 1 at eps = %.2e if the power continues (an upper bound on how far the fitted laws can hold)" % (sl, eps[sel][-1] * (1.0 / rat[sel][-1]) ** (1.0 / sl)))
# a^2 - 1 versus a - 1: the equation holds g = eps (a^2 - 1)
say()
say("== a-peak: g_pk = eps (a_pk^2 - 1) (equals e at the a-peak), a_pk = 1 + h(a-1); local pair slopes of ln g_pk, ln(a_pk^2 - 1), ln e_max")
for ch in "HL":
    D = np.array(Dl[ch]); eps = D - 3
    a = 1 + H[ch][2]
    g = eps * (a * a - 1)
    sl_g = np.diff(np.log(g)) / np.diff(np.log(eps))
    sl_a2 = np.diff(np.log(a * a - 1)) / np.diff(np.log(eps))
    sl_e = np.diff(np.log(H[ch][3])) / np.diff(np.log(eps))
    sl_a1 = np.diff(np.log(H[ch][2])) / np.diff(np.log(eps))
    say("   chain %sX  (pairs, eps mid): " % ch + "  ".join("%.4f" % x for x in np.sqrt(eps[1:] * eps[:-1])))
    say("      g_pk exponent (-slope)      : " + "  ".join("%.4f" % -x for x in sl_g))
    say("      (a_pk^2-1) exponent/2 = beta': " + "  ".join("%.4f" % (-x / 2) for x in sl_a2))
    say("      (a_pk - 1) exponent beta    : " + "  ".join("%.4f" % -x for x in sl_a1))
    say("      e_max exponent delta        : " + "  ".join("%.4f" % -x for x in sl_e))
    say("      e_max/g_pk                  : " + "  ".join("%.3f" % x for x in H[ch][3] / g))
# peak positions
say()
say("== positions: x_pk exponent kappa at each field's own peak (local pair slope of ln x_pk, HX)")
for j, (f, n, _, _) in enumerate(FIELDS):
    x = np.array([m["x_pk"] for m in J["res"]["H"][f]["meas"]])
    D = np.array(Dl["H"]); eps = D - 3
    s = np.diff(np.log(x)) / np.diff(np.log(eps))
    say("   %-4s kappa local: " % n + "  ".join("%.3f" % v for v in s))
    wx = np.array([m["w_x"] for m in J["res"]["H"][f]["meas"]])
    s = np.diff(np.log(wx / x)) / np.diff(np.log(eps))
    say("   %-4s w_x/x_pk exponent local: " % n + "  ".join("%.3f" % v for v in s))
json.dump(res, open("compare.json", "w"), indent=1)
open("compare.log", "w").write("\n".join(log) + "\n")
print("controls:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
