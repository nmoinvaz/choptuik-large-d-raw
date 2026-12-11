"""Independent integrator check: scipy DOP853 (float64) against the arb Taylor marcher, same start on the stable manifold.
Shares with the arb code: the ODEs as written and the stable-manifold series (evaluated once in arb, rounded to float64).
Does not share: the integrator, the critical-point finder, the precision.
  python3 crosscheck_scipy.py bgp bgp_roots.json   |   python3 crosscheck_scipy.py normal normal_roots.json"""
import sys, json, math
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import numpy as np
from scipy.integrate import solve_ivp
import mpmath as mp
import embedded_eps_n as E
from flint import arb, ctx

def start_state(model, eps_str, prec=200, sfrac=0.25):
    ctx.prec = prec
    eps = E.A(eps_str)
    K = int((prec + 16) / math.log2(1 / sfrac)) + 12
    ser = model.series(eps, K)
    rho = E.radius_series(ser)
    s1 = arb(rho * sfrac)
    return [float(x) for x in model.start(model.at(ser, s1))]

def G_bgp(eps, gamma, y0):
    g2 = 2 * gamma
    def f(t, y):
        u, u1, u2, u3 = y
        return [u1, u2, u3, (-(1 - eps**2) * u2 + u - u * u - g2 * u**3) / eps**2]
    ev = lambda t, y: y[1]
    ev.terminal = True; ev.direction = -1
    sol = solve_ivp(f, [0, 30], y0, method="DOP853", rtol=1e-13, atol=1e-16, events=ev)
    return sol.y_events[0][0][3], sol.t_events[0][0]

def G_normal(eps, k, y0, tend=80.0):
    def f(t, y):
        v, v1, w, w1 = y
        return [v1, 2 * v * (1 + w), w1, -eps * w - v * v]
    cnt = {"n": 0}
    ev = lambda t, y: y[1]
    sol = solve_ivp(f, [0, tend], y0, method="DOP853", rtol=1e-13, atol=1e-15, events=ev, dense_output=False)
    te, ye = sol.t_events[0], sol.y_events[0]
    # events with direction either; the first event is the first critical point (v' starts > 0 and goes down)
    return ye[k - 1][3], te[k - 1]

if __name__ == "__main__":
    kind, path = sys.argv[1], sys.argv[2]
    d = json.load(open(path))
    ok = True
    if kind == "bgp":
        from fractions import Fraction
        gam = float(Fraction(d["gamma"]))
        m = E.BGP(d["gamma"])
        for r in d["roots"][:3]:
            e = mp.mpf(r["B"]["eps"])
            for rel in (0.0, 1e-3, -1e-3):
                es = mp.nstr(e * (1 + rel), 50)
                y0 = start_state(m, es)
                Gs, t = G_bgp(float(es), gam, y0)
                Ga = E.shoot(m, es, 1, 300).mid()
                ctx.prec = 300
                print(f"n={r['n']} rel shift {rel:+.0e}: scipy G = {Gs:+.6e}, arb G = {float(Ga):+.6e}")
                if rel != 0:
                    ok &= abs(Gs - float(Ga)) < 1e-3 * abs(float(Ga)) + 1e-12      # float64 noise of the integrator: ~3e-13 absolute
                else:
                    ok &= abs(Gs) < 1e-9
        # control: wrong gamma in the integrator must break the agreement
        r = d["roots"][1]; es = mp.nstr(mp.mpf(r["B"]["eps"]) * (1 + 1e-3), 50)
        y0 = start_state(m, es)
        Gs, t = G_bgp(float(es), gam * 1.001, y0)
        Ga = float(E.shoot(m, es, 1, 300).mid())
        print(f"control (gamma*1.001 in the integrator): scipy {Gs:+.6e} vs arb {Ga:+.6e}: relative difference {abs(Gs-Ga)/abs(Ga):.2e}")
        ok &= abs(Gs - Ga) > 1e-3 * abs(Ga)
    else:
        m = E.Normal()
        for r in sorted(d["roots"], key=lambda r: r["k"])[:6]:
            k = r["k"]; e = mp.mpf(r["B"]["eps"])
            for rel in (0.0, 1e-4, -1e-4):
                es = mp.nstr(e * (1 + rel), 50)
                y0 = start_state(m, es)
                Gs, t = G_normal(float(es), k, y0, tend=float(r['B']['t_centre']) + 0.1)
                Ga = float(E.collect(m, es, k, 200)[k - 1][0].mid())
                print(f"k={k} rel shift {rel:+.0e}: scipy G = {Gs:+.6e}, arb G = {Ga:+.6e}")
                ok &= abs(Gs - Ga) < (1e-7 if rel == 0 else 1e-4 * abs(Ga) + 1e-9)
        k = 3; r = [x for x in d["roots"] if x["k"] == k][0]
        es = mp.nstr(mp.mpf(r["B"]["eps"]) * (1 + 1e-4), 50)
        y0 = start_state(m, es)
        Gs, _ = G_normal(float(es) * 1.001, k, y0, tend=float(r['B']['t_centre']) + 0.1)       # control: wrong eps in the integrator
        Ga = float(E.collect(m, es, k, 200)[k - 1][0].mid())
        print(f"control (eps*1.001 in the integrator): scipy {Gs:+.6e} vs arb {Ga:+.6e}")
        ok &= abs(Gs - Ga) > 1e-4 * abs(Ga) + 1e-9
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)
