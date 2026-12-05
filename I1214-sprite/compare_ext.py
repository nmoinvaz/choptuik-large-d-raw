"""#1214 E1: compare balances_ext.json with the measured exponents of #1204 (heights, widths). Rules: REPORT.md "Extension E1".
python compare_ext.py -> compare_ext.log.
Measured (HX, fit over D 3.045..3.033, `compare.py`/`stage3.json`): Ap .3438, Am .3332, beta .7869 (a-1), delta .6009 (e);
widths: relative x-width exponents rp(|p|) .4351, rp(|m|) .4174, ra(a-1) .5001, re(e) .6266, theta-width exponents
sg(|p|) .1842, sg(|m|) .4307, sg(a-1) .1159, sg(e) .1197.
tol_i = max(0.004, range of the last three local pair slopes), recomputed here from stage3.json with the same code."""
import json
import sys

import numpy as np
import sympy as sp

J = json.load(open("raw/scripts/stage3.json"))["res"]["H"]
D = np.array([3.2, 3.15, 3.1, 3.075, 3.05, 3.045, 3.0425, 3.038, 3.036, 3.033])
eps = D - 3
log = []


def say(s=""):
    print(s)
    log.append(s)


def expo(vals, sign=-1):
    """fit exponent over D <= 3.045 and tolerance max(0.004, range of the last three local slopes); sign -1: y ~ eps^-a"""
    sel = D <= 3.0451
    a = sign * np.polyfit(np.log(eps[sel]), np.log(vals[sel]), 1)[0]
    loc = sign * np.diff(np.log(vals)) / np.diff(np.log(eps))
    return float(a), float(max(0.004, np.ptp(loc[-3:])))


def get(f, key, sign=-1):
    return expo(np.array([q[key] for q in J[f]["meas"]]), sign)


def rel_w(f):
    return expo(np.array([q["w_x"] / q["x_pk"] for q in J[f]["meas"]]), +1)    # w_x/x_pk ~ eps^+r


M = {"Ap": get("absp", "h"), "Am": get("absm", "h"), "beta": get("am1", "h"), "delta": get("e", "h"),
     "rp_p": rel_w("absp"), "rp_m": rel_w("absm"), "ra": rel_w("am1"), "re": rel_w("e"),
     "sg_p": get("absp", "w_th", +1), "sg_m": get("absm", "w_th", +1), "sg_a": get("am1", "w_th", +1), "sg_e": get("e", "w_th", +1)}
for k, (v, t) in M.items():
    say("measured %-6s %.4f  tol %.4f" % (k, v, t))
say()
sym = {n: sp.Symbol(n) for n in ("Ap", "Am", "beta", "rp", "ra", "sg", "kappa", "gamma", "rc")}


def test(rel, rp="rp_p", sg="sg_p"):
    """residual and tolerance of one relation string 'Eq(l, r)' with the chosen width exponents"""
    e = sp.sympify(rel, locals=sym)
    f = e.lhs - e.rhs
    val = {"Ap": M["Ap"], "Am": M["Am"], "beta": M["beta"], "rp": M[rp], "ra": M["ra"], "sg": M[sg]}
    res = f
    tol = 0.0
    for n in ("Ap", "Am", "beta", "rp", "ra", "sg"):
        c = float(f.coeff(sym[n]))
        res = res.subs(sym[n], val[n][0])
        tol += abs(c) * val[n][1]
    unk = [str(s) for s in f.free_symbols if str(s) not in val]
    return float(res), tol, unk


rows = json.load(open("balances_ext.json"))
g = {}
for r in rows:
    if not r["grows"]:
        continue
    k = (tuple(r["a"]), tuple(r["c"]) if r["c"] else None, tuple(r["p"]), tuple(r["m"]))
    g.setdefault(k, []).append(r)
say("E1: %d rows admit growing fields (both p and m grow, beta > 0); %d dominant sets" % (sum(r["grows"] for r in rows), len(g)))
fits = []
for k, v in g.items():
    for r in v:
        outs = []
        okall = True
        # variants: p-equation widths from |p|, m-equation widths from |m|; test with both and require the one the relation involves
        for variant in (("rp_p", "sg_p"), ("rp_m", "sg_m")):
            ok = True
            parts = []
            for rel in r["rel_meas"]:
                res, tol, unk = test(rel, *variant)
                parts.append("%s: res %+.4f tol %.4f%s" % (rel.replace("Eq(", "").replace(")", ""), res, tol, " [free %s]" % unk if unk else ""))
                ok &= abs(res) <= tol
            outs.append((variant, ok, parts))
        fit = any(o[1] for o in outs)
        fits.append(dict(sets=[list(k[0]), k[1] and list(k[1]), list(k[2]), list(k[3])], case=[r["case_pm"], r["case_xc"]], fit=fit,
                         rel=r["rel_meas"], pos=r["rel_pos"]))
        say("%s | c %s | p %s | m %s | case %s %s | fits within drift (either width variant): %s" % ("{" + ",".join(k[0]) + "}", k[1] or "none", "{" + ",".join(k[2]) + "}", "{" + ",".join(k[3]) + "}", r["case_pm"], r["case_xc"], fit))
        for variant, ok, parts in outs[:1]:
            for p_ in parts:
                say("      " + p_)
        say("      with kappa, gamma, rc: " + ("; ".join(r["rel_pos"]).replace("Eq(", "").replace(")", "")))
json.dump(fits, open("compare_ext.json", "w"), indent=1)
open("compare_ext.log", "w").write("\n".join(log) + "\n")
nfit = sum(f["fit"] for f in fits)
say("\nbalances (case rows) whose every relation on (Ap, Am, beta, widths) holds within the drift: %d of %d" % (nfit, len(fits)))
