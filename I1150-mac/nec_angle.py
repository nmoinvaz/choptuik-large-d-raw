#!/usr/bin/env python3
"""The angle between the null-energy-condition lines at the centre of stored critical solutions (#1150), against
alpha = 2 arccot(D - 1) of C. Ecker, F. Ecker, D. Grumiller, PRD 112, L021505 (2025), arXiv:2411.09233.

States are hp's (hp/src/model.rs), in two layouts, Delta last in both:
    form A: p1, c0 | node i: p, m, a, c | m_h, a_h | Delta        (M values per field, half grid theta_j = pi j/M)
    form S: p1, c0 | node i: p, m, c    | m_h      | Delta
p, m are antiperiodic in theta (odd harmonics), a, c are pi-periodic; d/dtau = omega d/dtheta, omega = 2 pi/Delta.
The map (nec_map.py): v1 = sqrt(2) p1, f = c, U = -sqrt(2) m, V = sqrt(2) p. The NEC lines are p = 0 and m = 0. They
meet at x = 0 where p1(tau0) = 0, and the angle between them in (t, x), t = c0(tau0) tau, is the paper's alpha.

Per state:
  zeros   zeros of p1 on one period (theta in [0, 2 pi)) by trigonometric interpolation on the full grid of 2M points:
          sign changes on a sample 16 times finer, then Newton's method. Reported: the count; min_rel_v1prime =
          min |dp1/dtheta| / max |p1| over the zeros (1 for a sinusoid); min |p1| / max |p1| over the local extrema
          (a near-tangent extremum would make it small).
  vertex  the measurement of record. At each zero: sigma2 = lim (p + m)/x^2 at theta0 from the first J = 4 node
          fields (polynomial in x^2 through J points, evaluated at 0), alpha = 2 arctan |c0 sigma2 / (2 dp1/dtau)|.
          node-drop change = alpha(J = 4) - alpha(J = 3).
  lines   cross-check from the node fields alone: the zeros theta_p(x_i) of p and theta_m(x_i) of m nearest theta0 at the
          first J nodes; (tau_m - tau_p)/(2x) is even in x (m(x) = p(-x) order by order) and tends to sigma2/(2 dp1/dtau);
          alpha_lines = 2 arctan |c0 lim|.
  series  independent of hp's code: a float64 recursion of hp's centre equations from p1 and c0 to order kc, with
          coefficients scaled by the first node x0 (C_k = coef_k x0^k). Reported: the tail, max over the last 3 orders
          of max |C_k| over p, m, c; the match, max |series(x0) - node 0| over p, m, c (and a in form A); radius_est,
          the root-test radius in x from the last orders, x0 (T_k1 / T_K)^(1/(K - k1)), T_k = max |C_k| + max |C_k-1|
          over p and m, k1 = K - 20.
          Fields u = (n-1)(a^2 - 1), y = p - m (odd orders), sigma = p + m (even orders >= 2), c (even), P = (y^2 +
          sigma^2)/2, n = D - 2:
              (k + n - 1) u_k = (n-1) P_k + [uP]_k - [u^2]_k                                             (k even)
              k c_k = sum_{j>=2} u_j c_{k-j}                                                             (k even)
              c0 (k+n-1) sigma_k = (k-1) y_{k-1} + y'_{k-1} - sum_{j>=2} c_j (k-j+n-1) sigma_{k-j} - [cu sigma]_k
              c0 (k-1) y_k = (k-1) sigma_{k-1} + sigma'_{k-1} - sum_{j>=2} c_j (k-j-1) y_{k-j} - [cuy]_k  (k odd >= 3)
          with y_1 = 2 p1 and ' = d/dtau; products pointwise on the full grid.
Controls (each must fire):
  --flip3     the sign of p1's harmonic 3 flipped (node fields kept): the vertex angle or the zero count must change.
  D + 0.1     the formula at D + 0.1 compared with the measurement (in the report).
  --mutate=rec  the recursion's (n-1) in the u equation replaced by n: the series match must fail.
Pass criterion, fixed before the run: |alpha_vertex - alpha(D)| <= 3 alpha_err + 1e-13, where alpha_err is the larger
of the node-drop change and the resolution change (the other state of the same D, named per D in the report).
Usage: python3 -I nec_angle.py STATE.npz [--flip3] [--mutate=rec] [--J=4]    (prints one JSON line)
"""
import json
import sys

import numpy as np


def load(path):
    d = np.load(path, allow_pickle=False)
    meta = json.loads(str(d["meta"]))
    keys = [k for k in ("zh", "zl", "z2", "z3", "z4", "z5", "z6", "z7") if k in d.files]
    hi = np.array(d[keys[0]], dtype=float)
    lo = np.zeros_like(hi)
    for k in reversed(keys[1:]):
        lo = lo + d[k]
    return hi, lo, meta


def fields(hi, lo, meta):
    """(hi, lo) pairs per field: p1, c0, nodes [{p, m, (a), c}], Delta"""
    M, K = meta["M"], len(meta["nodes"])
    form = meta.get("form", "A")
    names = "pmc" if form == "S" else "pmac"
    nf = len(names)
    want = 2 * M + nf * M * K + (M if form == "S" else 2 * M) + 1
    assert len(hi) == want, (len(hi), want, form)
    g = lambda a, b: (hi[a:b], lo[a:b])
    nodes = []
    for i in range(K):
        b = 2 * M + nf * M * i
        nodes.append({nm: g(b + f * M, b + (f + 1) * M) for f, nm in enumerate(names)})
    return dict(p1=g(0, M), c0=g(M, 2 * M), nodes=nodes, Delta=hi[-1] + lo[-1], form=form)


class Trig:
    """trigonometric interpolant of a half-grid field: sign -1 antiperiodic (odd harmonics), +1 pi-periodic"""

    def __init__(self, f, sign):
        M = len(f)
        self.N = N = 2 * M
        self.F = np.fft.fft(np.concatenate([f, sign * f])) / N
        self.F[M] = 0.0
        self.k = np.fft.fftfreq(N, 1.0 / N)

    def __call__(self, th, d=0):
        th = np.atleast_1d(np.asarray(th, dtype=float))
        E = np.exp(1j * np.outer(th, self.k))
        return (E @ ((1j * self.k) ** d * self.F)).real

    def dense(self, L, d=0):
        """values on L N equispaced points of [0, 2 pi)"""
        G = np.zeros(L * self.N, dtype=complex)
        kk = self.k.astype(int)
        G[kk % (L * self.N)] = (1j * self.k) ** d * self.F
        return np.fft.ifft(G).real * L * self.N


def newton(fn, th, tol=1e-15, it=60):
    for _ in range(it):
        st = fn(th)[0] / fn(th, 1)[0]
        th -= st
        if abs(st) < tol:
            return th, True
    return th, False


def neville0(xs, ys):
    """the polynomial through (xs, ys) at 0"""
    P = list(ys)
    n = len(xs)
    for m in range(1, n):
        for i in range(n - m):
            P[i] = (xs[i + m] * P[i] - xs[i] * P[i + 1]) / (xs[i + m] - xs[i])
    return P[0]


def zeros_of(T, L=16):
    th = np.arange(L * T.N) * 2 * np.pi / (L * T.N)
    v = T.dense(L)
    idx = np.nonzero(np.sign(v) != np.sign(np.roll(v, -1)))[0]
    out = []
    for i in idx:
        z, ok = newton(T, th[i] + (th[1] - th[0]) * v[i] / (v[i] - v[(i + 1) % len(v)]))
        out.append((z % (2 * np.pi), ok))
    dv = T.dense(L, 1)
    ext = np.nonzero(np.sign(dv) != np.sign(np.roll(dv, -1)))[0]
    vmax = np.max(np.abs(v))
    min_ext = float(np.min(np.abs(v[ext])) / vmax) if len(ext) else None
    return sorted(out), vmax, min_ext


def nearest_zero(T, th0, L=16):
    """the zero of T nearest to th0 (circular distance), from sign changes on a sample L times finer, then Newton"""
    th = np.arange(L * T.N) * 2 * np.pi / (L * T.N)
    v = T.dense(L)
    idx = np.nonzero(np.sign(v) != np.sign(np.roll(v, -1)))[0]
    if len(idx) == 0:
        return th0, False
    h = th[1] - th[0]
    cand = th[idx] + h * v[idx] / (v[idx] - v[(idx + 1) % len(v)])
    dist = np.abs((cand - th0 + np.pi) % (2 * np.pi) - np.pi)
    c = cand[np.argmin(dist)]
    c = th0 + ((c - th0 + np.pi) % (2 * np.pi) - np.pi)
    return newton(T, c)


def centre_series(p1, c0, n, omega, K, s, mutate=None):
    """scaled centre-series coefficients (u, c, sigma, y) on the full grid, order 0..K, from half-grid p1, c0"""
    p1f = np.concatenate([p1, -p1])
    c0f = np.concatenate([c0, c0])
    N = len(p1f)
    kk = np.fft.fftfreq(N, 1.0 / N)
    kk[N // 2] = 0.0
    dt = lambda f: np.fft.ifft(1j * kk * np.fft.fft(f)).real * omega
    U, C, S, Y, P, W, V = (np.zeros((K + 1, N)) for _ in range(7))
    C[0] = c0f
    Y[1] = 2.0 * p1f * s
    nm1 = n if mutate == "rec" else n - 1
    for k in range(2, K + 1):
        if k % 2 == 0:
            P[k] = 0.5 * (sum(Y[j] * Y[k - j] for j in range(1, k, 2)) + sum(S[j] * S[k - j] for j in range(2, k - 1, 2)))
            uP = sum(U[j] * P[k - j] for j in range(2, k - 1, 2))
            u2 = sum(U[j] * U[k - j] for j in range(2, k - 1, 2))
            U[k] = (nm1 * P[k] + uP - u2) / (k + n - 1)
            C[k] = sum(U[j] * C[k - j] for j in range(2, k + 1, 2)) / k
            W[k] = sum(U[j] * S[k - j] for j in range(2, k - 1, 2))
            cus = sum(C[j] * W[k - j] for j in range(0, k - 3, 2))
            rhs = s * ((k - 1) * Y[k - 1] + dt(Y[k - 1]))
            rhs -= sum(C[j] * (k - j + n - 1) * S[k - j] for j in range(2, k - 1, 2)) + cus
            S[k] = rhs / (c0f * (k + n - 1))
        else:
            V[k] = sum(U[j] * Y[k - j] for j in range(2, k, 2))
            cuy = sum(C[j] * V[k - j] for j in range(0, k - 2, 2))
            rhs = s * ((k - 1) * S[k - 1] + dt(S[k - 1]))
            rhs -= sum(C[j] * (k - j - 1) * Y[k - j] for j in range(2, k - 1, 2)) + cuy
            Y[k] = rhs / (c0f * (k - 1))
    return U, C, S, Y


def measure(path, flip3=False, mutate=None, J=4):
    hi, lo, meta = load(path)
    F = fields(hi, lo, meta)
    D, M, nodes = float(meta["D"]), meta["M"], meta["nodes"]
    n = D - 2.0
    Delta = F["Delta"]
    omega = 2 * np.pi / Delta
    p1 = F["p1"][0] + F["p1"][1]
    c0 = F["c0"][0] + F["c0"][1]
    if flip3:
        T0 = Trig(p1, -1)
        T0.F[np.abs(T0.k) == 3] *= -1.0
        p1 = T0.dense(1)[:M]
    T1, Tc = Trig(p1, -1), Trig(c0, +1)
    zs, vmax, min_ext = zeros_of(T1)
    out = dict(state=path.split("/")[-1], D=D, M=M, form=F["form"], kc=meta.get("kc"), nodes=nodes[:J + 1],
               Delta=Delta, zeros=len(zs), zeros_converged=all(ok for _, ok in zs), flip3=flip3)
    out["theta0"] = [z for z, _ in zs]
    d1 = [abs(T1(z, 1)[0]) / vmax for z, _ in zs]
    out["min_rel_v1prime"] = min(d1)
    out["max_rel_v1prime"] = max(d1)
    out["min_rel_extremum"] = min_ext
    # node fields: sigma = p + m from the hi parts (exact when p ~ -m) plus the lo parts
    sig = [Trig((nd["p"][0] + nd["m"][0]) + (nd["p"][1] + nd["m"][1]), -1) for nd in F["nodes"]]
    Tp = [Trig(nd["p"][0] + nd["p"][1], -1) for nd in F["nodes"]]
    Tm = [Trig(nd["m"][0] + nd["m"][1], -1) for nd in F["nodes"]]
    verts = []
    for th0, _ in zs:
        pdot = omega * T1(th0, 1)[0]
        c00 = Tc(th0)[0]
        q = [sig[i](th0)[0] / nodes[i] ** 2 for i in range(len(nodes))]
        x2 = [x * x for x in nodes]
        s2 = {j: neville0(x2[:j], q[:j]) for j in (2, 3, 4, 5) if j <= len(nodes)}
        al = {j: 2 * np.arctan(abs(c00 * s2[j] / (2 * pdot))) for j in s2}
        hs, mids, lok = [], [], True
        for i in range(min(J, len(nodes))):
            tp, okp = nearest_zero(Tp[i], th0)
            tm, okm = nearest_zero(Tm[i], th0)
            lok &= okp and okm
            hs.append((tm - tp) / (2 * nodes[i]) / omega)
            mids.append((tm + tp) / 2)
        hl = {j: neville0(x2[:j], hs[:j]) for j in (3, 4) if j <= len(hs)}
        verts.append(dict(theta0=th0, pdot=pdot, c0=c00, sigma2=s2[J], sigma2_rel_change=abs(s2[J] - s2[J - 1]) / abs(s2[J]),
                          alpha=al[J], node_drop=al[J] - al[J - 1], alpha_by_J={str(j): al[j] for j in al},
                          alpha_lines=2 * np.arctan(abs(c00 * hl[J])), lines_node_drop=2 * np.arctan(abs(c00 * hl[J]))
                          - 2 * np.arctan(abs(c00 * hl[J - 1])), lines_ok=lok,
                          mid_minus_theta0=neville0(x2[:J], mids[:J]) - th0))
    out["vertices"] = verts
    out["alpha"] = verts[0]["alpha"]
    out["node_drop"] = max(abs(v["node_drop"]) for v in verts)
    out["alpha_spread_over_zeros"] = max(v["alpha"] for v in verts) - min(v["alpha"] for v in verts)
    out["alpha_lines"] = verts[0]["alpha_lines"]
    out["alpha_formula"] = 2 * np.arctan(1.0 / (D - 1.0))
    out["alpha_formula_D+0.1"] = 2 * np.arctan(1.0 / (D + 0.1 - 1.0))
    # the independent centre series at the first node
    K = int(meta.get("kc") or 80)
    s = nodes[0]
    U, C, S, Y = centre_series(F["p1"][0] + F["p1"][1], c0, n, omega, K, s, mutate)
    P_ = (S + Y) / 2
    M_ = (S - Y) / 2
    tail = max(max(np.max(np.abs(P_[k])), np.max(np.abs(M_[k])), np.max(np.abs(C[k]))) for k in range(K - 2, K + 1))
    nd = F["nodes"][0]
    full = lambda f, sg: np.concatenate([f, sg * f])
    dif = [np.max(np.abs(P_.sum(0) - full(nd["p"][0] + nd["p"][1], -1))),
           np.max(np.abs(M_.sum(0) - full(nd["m"][0] + nd["m"][1], -1))),
           np.max(np.abs(C.sum(0) - full(nd["c"][0] + nd["c"][1], 1)))]
    if "a" in nd:
        a_ser = np.sqrt(1.0 + U.sum(0) / (n - 1.0))
        dif.append(np.max(np.abs(a_ser - full(nd["a"][0] + nd["a"][1], 1))))
    out["centre_tail"] = float(tail)
    T_ = [max(np.max(np.abs(P_[k])), np.max(np.abs(M_[k]))) for k in range(K + 1)]
    k1 = max(K - 20, 2)
    out["radius_est"] = float(s * np.exp(-(np.log(T_[K] + T_[K - 1]) - np.log(T_[k1] + T_[k1 + 1])) / (K - k1)))
    out["series_match"] = float(max(dif))
    out["series_match_by_field"] = [float(v) for v in dif]
    out["max_p1"] = float(vmax)
    return out


def main(argv):
    path = argv[1]
    flip3 = "--flip3" in argv
    mut = next((a.split("=", 1)[1] for a in argv if a.startswith("--mutate=")), None)
    J = int(next((a.split("=", 1)[1] for a in argv if a.startswith("--J=")), 4))
    out = measure(path, flip3, mut, J)
    print(json.dumps(out, default=float))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
