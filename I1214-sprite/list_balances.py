"""Write balances.txt from balances.json (made by balance.py --real). No measured exponent is read here."""
import collections
import json

rows = json.load(open("balances.json"))
T = {"P1": "(x-c) x p_x", "P2": "omega x p_th", "P3": "G p", "P4": "c p", "P5": "(n/2) c u",
     "M1": "(x+c) x m_x", "M2": "omega x m_th", "M3": "G m", "M4": "c m", "M5": "(n/2) c u",
     "A1": "2 x a_x", "A2": "a e", "A3": "eps a (a^2-1)", "C1": "x c_x", "C2": "eps c (a^2-1)"}
import re


def eq(strs):
    """'Eq(Ap - beta, -1/2)' -> 'Ap - beta = -1/2'"""
    return "; ".join(re.sub(r"Eq\((.*), (.*)\)", r"\1 = \2", x) for x in strs) or "none"


out = []
out.append("Enumeration of dominant balances (balance.py --real): %d consistent (case, balance) rows, 16 cases of" % len(rows))
out.append("(p vs m, x vs c) x subsets of terms. Growth filter (delta = 2 max(Ap, Am) > 0 and beta > 0, as #1204 shows): %d rows." % sum(r["grows"] for r in rows))
out.append("Rows without growth (Ap, Am <= 0 or beta = 0) are listed by count only: they have e, p, m not growing as eps -> 0.")
out.append("")
g = collections.OrderedDict()
for r in rows:
    k = (tuple(r["a"]), tuple(r["c"]) if r["c"] else None, tuple(r["p"]), tuple(r["m"]), r["grows"])
    g.setdefault(k, []).append(r)
n_nogrow = sum(len(v) for k, v in g.items() if not k[4])
out.append("Rows without growth: %d in %d dominant sets (all have a-equation {A1,..} or beta = 1/2 / Ap, Am = 0)." % (n_nogrow, sum(1 for k in g if not k[4])))
out.append("")
out.append("Balances with growing fields (each line: dominant terms per equation; relations among Ap, Am, beta; relations including")
out.append("the position exponent kappa and the c exponent gamma; cases in which it is consistent):")
i = 0
for k, v in g.items():
    if not k[4]:
        continue
    i += 1
    out.append("")
    out.append("B%d  a-eq %s | c-eq %s | p-eq %s | m-eq %s" % (i, "{" + ",".join(k[0]) + "}",
               "NO power-law balance" if k[1] is None else "{" + ",".join(k[1]) + "}", "{" + ",".join(k[2]) + "}", "{" + ",".join(k[3]) + "}"))
    out.append("     terms: " + "; ".join("%s = %s" % (t, T[t]) for t in sorted(set(k[0]) | set(k[2]) | set(k[3]))))
    for r in v:
        out.append("     case %-10s %-9s  relations on (Ap, Am, beta): %s" % (r["case_pm"], r["case_xc"], eq(r["rel_meas"])))
        out.append("                                  with kappa, gamma: %s" % (eq(r["rel_pos"])))
open("balances.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
