"""#1129: check of mobw/mobius_mp.py (the horizon series in w = (1 - z)/z) against mob1129's Moebius-t series, before
any w run is read (criteria in ../README.md).
    check_w.py STATE.npz MOBDIR [--K=30] [--dps=100] [--mutate=h1]
1. sympy: z d/dz = -h d/dt and z^2 d/dz = -e d/dt for t's h, e (z = (1 - t)/(1 + a t)) and for w's (z = 1/(1 + w));
   t's L_k diagonal k (1 + a + 2 c_1)/(1 + a) equals the generic k (2 h_0 c_1 + h_1 - e_1); w = (1 + a) t/(1 - t);
   [t^k] (t/(1 - t))^j = C(k - 1, j - 1) for 1 <= j <= k <= 12.
2. Numbers: the state's horizon series to order K at DPS digits in t (a = 1 and 8, MOBDIR's module) and in w (mobw).
   Identity, per field U, V, X, c, G, order k and theta point: y_k = sum_{j=1..k} (1 + a)^j C(k - 1, j - 1) beta_j
   (y_0 = beta_0). rel = max over theta |y_k - sum| / max over theta |y_k|. PASS iff rel <= 1e-50 at every field and order.
--mutate=h1 runs the w series with h_1 = 1 + 1e-30 (a wrong z d/dz): the check must FAIL. Exit 0 iff the check did
what it must."""
import sys
import json
import math
import importlib.util
import numpy as np
import mpmath as mp
import sympy as sp

sys.path.insert(0, "/Users/nathan/Source/choptuik-large-d/solver/factored_s")
from profile_s import load_state, two_pi_of  # noqa: E402

FIELDS = ("U", "V", "X", "c", "G")
HERE = __file__.rsplit("/", 1)[0]
MUT = next((x.split("=")[1] for x in sys.argv if x.startswith("--mutate=")), "")
THR = mp.mpf("1e-50")


def opt(name, dflt):
    return next((type(dflt)(x.split("=", 1)[1]) for x in sys.argv if x.startswith(f"--{name}=")), dflt)


def sym():
    t, w, a, c1 = sp.symbols("t w a c1")
    ok = True
    zt = (1 - t) / (1 + a * t)
    ht, et = (1 - t) * (1 + a * t) / (1 + a), (1 - t) ** 2 / (1 + a)
    ok &= sp.simplify(-zt / sp.diff(zt, t) - ht) == 0
    ok &= sp.simplify(-zt ** 2 / sp.diff(zt, t) - et) == 0
    zw = 1 / (1 + w)
    ok &= sp.simplify(-zw / sp.diff(zw, w) - (1 + w)) == 0
    ok &= sp.simplify(-zw ** 2 / sp.diff(zw, w) - 1) == 0
    h0, h1 = sp.Poly(sp.expand(ht), t).coeff_monomial(1), sp.Poly(sp.expand(ht), t).coeff_monomial(t)
    e1 = sp.Poly(sp.expand(et), t).coeff_monomial(t)
    ok &= sp.simplify(2 * h0 * c1 + h1 - e1 - (1 + a + 2 * c1) / (1 + a)) == 0
    ok &= sp.simplify((1 - zt) / zt - (1 + a) * t / (1 - t)) == 0
    for j in range(1, 13):
        ser = sp.series((t / (1 - t)) ** j, t, 0, 13).removeO()
        ok &= all(ser.coeff(t, k) == math.comb(k - 1, j - 1) for k in range(j, 13))
    print("sympy: operator identities in t and w, L_k diagonal, w(t), [t^k](t/(1-t))^j:", "PASS" if ok else "FAIL",
          flush=True)
    return ok


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def series(mod, D, M, a, K, Q0, om):
    o = mod.make(D, M, a, backend="mp", ks=K)
    o.horizon(Q0, om)
    return {nm: o.series[nm] for nm in FIELDS}


def main():
    path, mobdir = [x for x in sys.argv[1:] if not x.startswith("--")]
    K, dps = opt("K", 30), opt("dps", 100)
    ok_sym = sym()
    mp.mp.dps = dps
    mt, mh, Dl = load_state(path)
    D, M = float(mt["D"]), int(mt["M"])
    Q0 = np.array([2 * mp.mpf(v) for v in mh], dtype=object)
    om = two_pi_of("exact") / mp.mpf(Dl)
    tmod = load("mob_t", mobdir + "/mobius_mp.py")
    wmod = load("mob_w", HERE + "/mobw/mobius_mp.py")
    wmod.MUT = mp.mpf("1e-30") if MUT == "h1" else 0
    beta = series(wmod, D, M, float("inf"), K, Q0, om)
    rows, worst = [], mp.mpf(0)
    for a in (1, 8):
        y = series(tmod, D, M, a, K, Q0, om)
        for nm in FIELDS:
            for k in range(K + 1):
                if k == 0:
                    s = beta[nm][0]
                    cond = mp.mpf(1)
                else:
                    terms = [mp.mpf(1 + a) ** j * math.comb(k - 1, j - 1) * beta[nm][j] for j in range(1, k + 1)]
                    s = sum(terms[1:], terms[0])
                    cond = max(sum(abs(tt[i]) for tt in terms) for i in range(M))
                ny = max(abs(v) for v in y[nm][k])
                d = max(abs(u - v) for u, v in zip(y[nm][k], s))
                r = d / ny if ny else d
                worst = max(worst, r)
                rows.append(dict(a=a, field=nm, k=k, rel=float(r), log10_y=float(mp.log10(ny)) if ny else None,
                                 cond=float(cond / ny) if ny else None))
        wa = max(r["rel"] for r in rows if r["a"] == a)
        print(f"a {a}: largest rel over fields and orders 0..{K} {wa:.3e}; largest sum|terms|/|y| "
              f"{max(r['cond'] for r in rows if r['a'] == a and r['cond']):.3e}", flush=True)
    ok_num = worst <= THR
    print(f"identity y_k = sum (1+a)^j C(k-1,j-1) beta_j at K {K}, {dps} digits: largest rel {float(worst):.3e} "
          f"against {float(THR):.0e}: {'PASS' if ok_num else 'FAIL'}", flush=True)
    o = opt("out", "")
    if o:
        with open(o, "w") as fh:
            json.dump(dict(K=K, dps=dps, mutate=MUT, sym=ok_sym, num=ok_num, worst=float(worst), rows=rows), fh)
    if MUT:
        good = not ok_num
        print(f"control --mutate={MUT}: the identity must FAIL:", "OK (fired)" if good else "NOT FIRED", flush=True)
        sys.exit(0 if good else 1)
    sys.exit(0 if ok_sym and ok_num else 1)


if __name__ == "__main__":
    main()
