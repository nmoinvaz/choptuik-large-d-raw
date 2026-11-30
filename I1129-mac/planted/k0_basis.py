"""#1129: K_0 on one basis (t5's question: #1126's 184 at D 1e3, x_l 0.7, against interior_mp.py's 146 at z_J 1/2 and
173 at 2/3 on the same state D1000.npz).
    k0_basis.py STATE.npz [--K=300] [--bits=326] [--tol=1e-64] [--json=OUT.json]
    k0_basis.py --planted [--mutate=tol]
One state, two coefficient sets to the same K: #1126's own float64 centre0 (solver/factored_s/interior_s.py, main,
identical to c0cefd4d), and interior_mp.py's centre0 at --bits from the state's values rounded to 106 bits (as its
--ref series). Per set: R_c by #1126's estimator (slope of log10 max|a_k| over k in [K/2, K], fields p, m, c, B) and by
interior_mp.py's (smallest |a_k|^(-1/k) over the same orders and fields); K_0 at x = 0.7 (#1126's x_l), sqrt(1/2) and
sqrt(2/3) by #1126's rule (per field, the last order whose max_theta |a_k| x^k times 1/(1 - x/R_c) exceeds tol of
max_theta |S(x)|, plus 1; the set's own R_c) and by interior_mp.py's (the first order from which max over fields of
max_theta |a_k| x^k / max_theta |S| stays below tol through K). Per order: the float64 set's difference from the
--bits set, max over fields and theta, over the --bits set's max_theta |a_k|.
--planted: a_k = R^-k on every field and theta (R 1.5 and 1.86, K 300); both rules must give the order
ceil(log10(tol)/log10(x/R)) within +-1, and the two estimators R to 1e-6 relative (the slope fit) and to 1% (the
k-th root at k >= K/2 has no prefactor here). --mutate=tol gives the rules 1e3 tol while the prediction keeps tol:
the planted check must FAIL. Exit 1 if the planted check fails."""
import sys
import json
import math
import time

import numpy as np
import mpmath as mp

sys.path.insert(0, "/Users/nathan/Source/choptuik-large-d/solver/factored_s")
import interior_s as I6  # noqa: E402  #1126's script, float64
import interior_mp as IM  # noqa: E402  #1129's port

FIELDS = ("p", "m", "c", "B")


def opt(name, dflt):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{name}=")), dflt)


def norms(F):
    """per field, max_theta |a_k| as float64 arrays (log-safe for mpf: through mpmath's log10)"""
    out = {}
    for f in FIELDS:
        A = F[f]
        if A.dtype == object:
            out[f] = np.array([float(mp.log10(max(abs(v) for v in A[k]))) if any(v != 0 for v in A[k]) else -np.inf
                               for k in range(A.shape[0])])
        else:
            with np.errstate(divide="ignore"):
                out[f] = np.log10(np.abs(A).max(1))
    return out


def R_slope(ln, K):
    ks = np.arange(K // 2, K + 1)
    y = np.max([ln[f][ks] for f in FIELDS], axis=0)
    return 10 ** (-np.polyfit(ks, y, 1)[0])


def R_root(ln, K):
    return min(min(10 ** (-ln[f][k] / k) for k in range(K // 2, K + 1) if np.isfinite(ln[f][k])) for f in FIELDS)


def values(F, x):
    """per field log10 max_theta |S(x)|"""
    out = {}
    for f in FIELDS:
        A = F[f]
        if A.dtype == object:
            with mp.workprec(400):
                v = A[-1].copy()
                for k in range(A.shape[0] - 2, -1, -1):
                    v = v * mp.mpf(x) + A[k]
                out[f] = float(mp.log10(max(abs(e) for e in v)))
        else:
            out[f] = float(np.log10(np.abs(I6.ev(A, x)[0]).max()))
    return out


def k0_rules(ln, val, x, K, Rc, tol):
    lt = math.log10(tol)
    lx = math.log10(x)
    gt = -math.log10(1 - x / Rc) if Rc > x else math.inf
    per = []
    for f in FIELDS:
        t = ln[f] + lx * np.arange(K + 1) + gt - val[f]
        above = np.nonzero(t > lt)[0]
        per.append(int(above[-1]) + 1 if len(above) else 0)
    k1126 = max(per)
    T = np.max([ln[f] + lx * np.arange(K + 1) - val[f] for f in FIELDS], axis=0)
    k1129 = next((k for k in range(K + 1) if np.all(T[k:] < lt)), None)
    return k1126, per, k1129, float(T[K])


def planted(tol):
    ok, K = True, 300
    for R in (1.5, 1.86):
        ln = {f: -np.arange(K + 1) * math.log10(R) for f in FIELDS}
        rs, rr = R_slope(ln, K), R_root(ln, K)
        okR = abs(rs / R - 1) <= 1e-6 and abs(rr / R - 1) <= 0.01
        for x in (0.7, math.sqrt(0.5), math.sqrt(2 / 3)):
            val = {f: -math.log10(1 - x / R) for f in FIELDS}  # the geometric sum
            pred = math.ceil(math.log10(tol) / math.log10(x / R))
            a, _, b, _ = k0_rules(ln, val, x, K, rs, tol * (1e3 if opt('mutate', '') == 'tol' else 1))
            okx = abs(a - pred) <= 1 and b is not None and abs(b - pred) <= 1
            ok &= okx and okR
            print(f"planted R {R}: estimators {rs:.6f} (slope), {rr:.6f} (root); x {x:.4f}: predicted {pred}, "
                  f"#1126's rule {a}, interior_mp's {b}: {'PASS' if okx and okR else 'FAIL'}")
    print("planted:", "PASS" if ok else "FAIL")
    return ok


def main():
    tol = float(opt("tol", "1e-64"))
    if "--planted" in sys.argv:
        sys.exit(0 if planted(tol) else 1)
    path = [x for x in sys.argv[1:] if not x.startswith("--")][0]
    K, bits = int(opt("K", "300")), int(opt("bits", "326"))
    mt, z64 = I6.load(path)
    M, n = int(mt["M"]), float(mt["D"]) - 2
    om = 2 * math.pi / z64[-1]
    Do, De = I6.dmat_odd(M), I6.dmat_even(M)
    Ainv = np.linalg.inv(om * De - (n - 1) * np.eye(M))
    t0 = time.time()
    F64 = I6.centre0(z64[:M], z64[M:2 * M], om, n, M, K, Do, Ainv)
    t64 = time.time() - t0
    mtx, zx, z = IM.load(path, 106)
    D = mp.mpf(mtx.get("D_str", mtx["D"]))
    t0 = time.time()
    Fmp = IM.centre0(z[:M], z[M:2 * M], z[-1], D - 2, M, K, bits)
    tmp = time.time() - t0
    out = dict(state=path, K=K, bits=bits, tol=tol, sec_f64=t64, sec_mp=tmp, sets={})
    lns = {"float64 (#1126)": norms(F64), f"{bits} bits (#1129)": norms(Fmp)}
    sets = {"float64 (#1126)": F64, f"{bits} bits (#1129)": Fmp}
    print(f"state {path} D {float(D):g} M {M} K {K}: float64 series {t64:.1f} s, {bits}-bit {tmp:.0f} s")
    for name, ln in lns.items():
        rs, rr = R_slope(ln, K), R_root(ln, K)
        rows = []
        for x in (0.7, math.sqrt(0.5), math.sqrt(2 / 3)):
            val = values(sets[name], x)
            a, per, b, TK = k0_rules(ln, val, x, K, rs, tol)
            a2, per2, _, _ = k0_rules(ln, val, x, K, rr, tol)
            rows.append(dict(x=x, z=x * x, k0_1126_rule=a, k0_1126_per_field=per, k0_1126_rule_rootR=a2,
                             k0_1129_rule=b, log10_T_K=TK))
            print(f"  {name}: x {x:.4f} (z {x * x:.4f}): K_0 by #1126's rule {a} (p, m, c, B {per}; with the k-th-root "
                  f"R_c {a2}), by interior_mp's rule {b}; T(K) 1e{TK:.1f}")
        out["sets"][name] = dict(R_slope=rs, R_root=rr, rows=rows,
                                 log10_norm={f: [float(v) for v in ln[f]] for f in FIELDS})
        print(f"  {name}: R_c by #1126's slope fit {rs:.4f}, by interior_mp's smallest k-th root {rr:.4f} "
              f"(orders {K // 2}..{K})")
    # float64 against the --bits set, order by order
    rel = []
    for k in range(K + 1):
        w = 0.0
        for f in FIELDS:
            ref = [mp.mpf(v) for v in Fmp[f][k]]
            nr = max(abs(v) for v in ref)
            if nr == 0:
                continue
            d = max(abs(mp.mpf(float(a)) - b) for a, b in zip(F64[f][k], ref))
            w = max(w, float(mp.log10(d / nr)) if d else -400.0)
        rel.append(w)
    out["log10_rel_f64"] = rel
    print("  float64 against %d bits, log10 of the relative difference at orders 0, 50, 100, 150, 200, 250, %d: %s"
          % (bits, K, ", ".join("%.1f" % rel[k] for k in (0, 50, 100, 150, 200, 250, K))))
    jo = opt("json", "")
    if jo:
        json.dump(out, open(jo, "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
