"""Planted toys T1, T2 of REPORT.md, solved numerically; exponents fitted like the real heights (#1214).
python -I toy_numeric.py   -> toy_numeric.log, toy_numeric.json; exit 0 iff every pre-registered pass rule holds.

T1: 2 x a_x = a (F^2 - eps^k (a^2 - 1)), F^2 = eps^-0.6 exp(-(ln(x/x0))^2 / 2), a = 1 far inside.
T2: adds x c_x = eps^kc c (a^2 - 1), c(1) = 1, so -ln c(0) = integral of eps^kc (a^2 - 1) d ln x.
Mutations: T1 with k = 2 (the cubic term's power); T2 with kc = 2 (the c-equation's power).
"""
import json
import sys

import numpy as np
from scipy.integrate import solve_ivp

ALPHA0 = 0.30
X0 = 0.02
S0 = np.log(X0)
EPS = 10.0 ** np.array([-2.5, -3.0, -3.5, -4.0, -4.5, -5.0, -5.5])


def solve(eps, k, kc):
    """w = ln a, L = -ln c accumulated outward; returns max(a - 1), -ln c(0)"""
    E = lambda s: eps ** (-2 * ALPHA0) * np.exp(-0.5 * (s - S0) ** 2)

    def rhs(s, y):
        w, L = y
        a2m1 = np.expm1(2 * w)
        return [0.5 * (E(s) - eps ** k * a2m1), eps ** kc * a2m1]

    s_a, s_b = S0 - 10.0, 0.0   # x = 1 at s = 0; the bump is negligible beyond S0 + 10
    s_eval = np.linspace(s_a, s_b, 20001)
    sol = solve_ivp(rhs, (s_a, s_b), [0.0, 0.0], method="Radau", t_eval=s_eval, rtol=1e-10, atol=1e-13)
    assert sol.success, sol.message
    a = np.exp(sol.y[0])
    return float(np.max(a - 1.0)), float(sol.y[1][-1])


def fit(y):
    """log-log slope of y against eps (least squares over all eps, the same code path for every toy)"""
    return float(np.polyfit(np.log(EPS), np.log(y), 1)[0])


def run(k, kc):
    h, L = zip(*[solve(e, k, kc) for e in EPS])
    return fit(np.array(h)), fit(np.array(L))


def main():
    out, log = {}, []

    def say(s):
        print(s, flush=True)
        log.append(s)

    ok = True
    # T1 and its mutation (k = 2); T2 reads the same run's -ln c(0)
    for name, k, kc, pred_beta, pred_L in (("T1/T2 (k=1, kc=1)", 1, 1, ALPHA0 + 0.5, -2 * ALPHA0),
                                           ("T1 mutated (k=2, kc=2)", 2, 2, ALPHA0 + 1.0, -2 * ALPHA0),
                                           ("T2 mutated (k=1, kc=2)", 1, 2, ALPHA0 + 0.5, 2 - 2 * (ALPHA0 + 0.5))):
        sl_h, sl_L = run(k, kc)
        out[name] = dict(k=k, kc=kc, fit_h_slope=sl_h, fit_L_slope=sl_L, pred_beta=pred_beta, pred_L=pred_L)
        say("%-24s max(a-1) ~ eps^%.4f (predicted %.4f, -beta)  -ln c(0) ~ eps^%.4f (predicted %.4f)" % (name, sl_h, -pred_beta, sl_L, pred_L))
    t1, t1m, t2m = (out["T1/T2 (k=1, kc=1)"], out["T1 mutated (k=2, kc=2)"], out["T2 mutated (k=1, kc=2)"])
    checks = {
        "T1 recovered (|-slope - 0.80| <= 0.02)": abs(-t1["fit_h_slope"] - 0.80) <= 0.02,
        "T1 mutated: new relation recovered (|-slope - 1.30| <= 0.02)": abs(-t1m["fit_h_slope"] - 1.30) <= 0.02,
        "T1 mutated: unmutated prediction 0.80 rejected (|-slope - 0.80| >= 0.1)": abs(-t1m["fit_h_slope"] - 0.80) >= 0.1,
        "T2 recovered (|slope(-ln c) + 0.60| <= 0.03)": abs(t1["fit_L_slope"] + 0.60) <= 0.03,
        "T2 mutated: new exponent recovered (|slope - 0.40| <= 0.03)": abs(t2m["fit_L_slope"] - 0.40) <= 0.03,
        "T2 mutated: unmutated -0.60 rejected (|slope + 0.60| > 0.5)": abs(t2m["fit_L_slope"] + 0.60) > 0.5,
    }
    for k_, v in checks.items():
        say("%-72s %s" % (k_, "PASS" if v else "FAIL"))
        ok &= v
    out["checks"] = {k_: bool(v) for k_, v in checks.items()}
    json.dump(out, open("toy_numeric.json", "w"), indent=1)
    open("toy_numeric.log", "w").write("\n".join(log) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
