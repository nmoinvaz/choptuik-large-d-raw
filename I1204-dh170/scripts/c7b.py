"""C7b (criteria.md, Amendment 5): the pipeline's pulses against the same states marched from every second node.
python -I c7b.py     writes c7b.json and c7b.log; exit 1 when a control fails (faithfulness, corruption), exit 2 when a bar fails, else 0"""
import json
import os
import sys
import warnings

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402

import files1204 as F  # noqa: E402
import lib1204 as L  # noqa: E402

log = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    log.append(s)


LAYOUT = {"A": None, "B": (0.0025, 0.01, 0.05, 0.16, 0.3), "Bp": (0.0025, 0.005, 0.02, 0.1, 0.23, 0.3)}


def sample_layout(path, layout="A", corrupt=None, xs=L.XGRID):
    """as lib1204.sample_state, marching between the kept nodes of [XMIN, XMAX] (layout A: all; B and Bp: the listed x);
    corrupt = (x_node, comp, factor(theta)) multiplies that component ("p", "m" or "a") of that node by factor on the half grid before marching"""
    S = L.load(path)
    M = S["M"]
    nd = [n for n in S["nodes"] if L.XMIN * 0.999 <= n["x"] <= L.XMAX * 1.001]
    if corrupt is not None:
        th = np.pi * np.arange(M) / M
        for n in nd:
            if abs(n["x"] - corrupt[0]) < 1e-12:
                n[corrupt[1]] = n[corrupt[1]] * corrupt[2](th)
    if LAYOUT[layout] is not None:
        nd = [n for n in nd if any(abs(n["x"] - x) < 1e-12 for x in LAYOUT[layout])]
        assert len(nd) == len(LAYOUT[layout]), (path, [n["x"] for n in nd])
    mr = L.Marcher(S["D"], M, S["Delta"])
    P, Mm, A = (np.full((len(xs), M), np.nan) for _ in range(3))
    for i in range(len(nd) - 1):
        x0, x1 = nd[i]["x"], nd[i + 1]["x"]
        sel = np.where((xs >= x0) & ((xs < x1) | ((xs <= x1) & (x1 >= L.XMAX * 0.999))))[0]
        te = xs[sel]
        if len(te) == 0 or te[-1] < x1:
            te = np.concatenate([te, [x1]])
        y0 = np.concatenate([nd[i]["p"], nd[i]["m"], nd[i]["a"], nd[i]["c"]])
        with warnings.catch_warnings(), np.errstate(all="ignore"):
            warnings.simplefilter("ignore")
            sol = solve_ivp(mr.rhs, (x0, x1), y0, method="DOP853", t_eval=te, rtol=1e-12, atol=1e-14)
        if not sol.success or sol.y.shape[1] != len(te) or not np.all(np.isfinite(sol.y)):
            raise RuntimeError("march failed %s %g-%g" % (path, x0, x1))
        for t, j in enumerate(sel):
            P[j], Mm[j], A[j] = sol.y[:M, t], sol.y[M:2 * M, t], sol.y[2 * M:3 * M, t]
    return dict(D=S["D"], M=M, p=P, m=Mm, a=A, nodes=[n["x"] for n in nd])


def pulse_of(r):
    return L.Pulse(r["D"], r["M"], r["p"], r["m"], r["a"])


def sup(PA, PB, name):
    mA, mB = L.measure(PA, name), L.measure(PB, name)
    pr = L.pair(PA, mA, PB, mB, name, "fwhm")
    if pr["valid"]:
        return "R", pr["supR"], mA, mB
    if pr["validS"]:
        return "S", pr["supS"], mA, mB
    return None, None, mA, mB


fail = 0
bar = L.T / 3
cc = F.chain("H")
fac = lambda th: 1 + 1e-2 * np.cos(2 * th)  # noqa: E731
own = {"absp": "p", "absm": "m", "am1": "a", "e": "p"}
# faithfulness of the copy: all nodes kept
D0, f0 = cc[2]
same = all(np.array_equal(L.sample_state(f0)[k], sample_layout(f0, "A")[k], equal_nan=True) for k in "pma")
say("faithfulness (layout A against lib1204.sample_state at D %.4f): %s" % (D0, "bit for bit" if same else "DIFFERS"))
fail += not same


fired_set = set()


def control(ci, layout, node, need):
    D0, f0 = cc[ci]
    PB = pulse_of(sample_layout(f0, layout))
    say("control: D %.4f layout %s (nodes %s), node %g times 1 + 1e-2 cos 2 theta in the field's own component, A with it, %s without" % (
        D0, layout, LAYOUT[layout], node, layout))
    cache, out, nofire = {}, {}, 0
    for name in L.FIELDS:
        comp = own[name]
        if comp not in cache:
            cache[comp] = pulse_of(sample_layout(f0, "A", corrupt=(node, comp, fac)))
        kind, s, _, _ = sup(cache[comp], PB, name)
        out[name] = None if s is None else dict(variant=kind, supR=s)
        ok = s is not None and s > bar
        req = name in need
        nofire += req and not ok
        fired_set.add((layout, name)) if ok else None
        say("   %-5s (component %s) sup R %s: %s" % (name, own[name], "-" if s is None else "%.3g (%s)" % (s, kind),
                                                      ("FIRES" if ok else "DOES NOT FIRE") if req else ("fires" if ok else "not covered (not required)")))
    return out, nofire == 0


ctl = {}
ctl["Bp_3.05"], _ = control(4, "Bp", 0.01, ())
ctl["B_3.1"], _ = control(2, "B", 0.02, ())
uncovered = [n for n in L.FIELDS if not any((k, n) in fired_set for k in ("B", "Bp"))]
say("coverage: %s" % ", ".join("%s by %s" % (n, "+".join(k for k in ("B", "Bp") if (k, n) in fired_set) or "NOTHING") for n in L.FIELDS))
fail += bool(uncovered)
if fail:
    json.dump(dict(control=ctl, faithful=bool(same)), open("c7b.json", "w"), indent=1)
    open("c7b.log", "w").write("\n".join(log) + "\n")
    say("controls FAILED: stop")
    sys.exit(1)
# the real check, chain H, all six D
res = {}
nbad = 0
for D, f in cc:
    PA = pulse_of(L.sample_state(f))
    PL = {k: pulse_of(sample_layout(f, k)) for k in ("B", "Bp")}
    say("D %.4f" % D)
    for name in L.FIELDS:
        vals = {}
        for k in ("B", "Bp"):
            kind, s, mA, mB = sup(PA, PL[k], name)
            vals[k] = dict(variant=kind, supR=s, dh=float(abs(mB["h"] - mA["h"]) / mA["h"]))
        ss = [v["supR"] for v in vals.values()]
        worst = None if any(x is None for x in ss) else max(ss)
        ok = worst is not None and worst <= bar
        nbad += not ok
        res.setdefault(name, []).append(dict(D=D, layouts=vals, worst=worst, ok=bool(ok)))
        say("   %-5s B %s  Bp %s  max |dh|/h %.1e  %s" % (name, "-" if ss[0] is None else "%.3g (%s)" % (ss[0], vals["B"]["variant"]),
                                                     "-" if ss[1] is None else "%.3g (%s)" % (ss[1], vals["Bp"]["variant"]),
                                                     max(v["dh"] for v in vals.values()), "ok" if ok else "NOT RESOLVED (no R or S, or above the bar)"))
json.dump(dict(control=ctl, faithful=bool(same), res=res, bar=bar), open("c7b.json", "w"), indent=1)
open("c7b.log", "w").write("\n".join(log) + "\n")
say("bar T/3 = %.4g: %d of %d field-D entries not resolved" % (bar, nbad, sum(len(v) for v in res.values())))
sys.exit(2 if nbad else 0)
