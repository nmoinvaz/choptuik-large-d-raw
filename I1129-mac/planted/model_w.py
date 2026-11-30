"""#1129, model check M6: the w route (criteria in ../README.md, written 2026-11-30 16:27 UTC, before any run).
    model_w.py [--mutate=nu] [--out=OUT.json]
In w = (1 - z)/z (no a) the model z(1-z) Y_z + nu Y = G(z) is w Y_w - nu Y = F(w), F = -(1+w)^2 / (w^2 + s^2 (1+w)^2),
so (k - nu) beta_k = F~_k order by order. Identity (exact): y_N = sum_{k=1..N} (1+a)^k C(N-1, k-1) beta_k, y the
t = (1-z)/(1+az) coefficients of model_rec.py. Route W at B = 106 bits: F~ by its three-term recurrence from data rounded
to B bits, beta_N = F~_N / (-delta); L_W = log10(rel err / 2^-B) <= log10(N) + 1. Reported: L_conv, y_N summed from the
B-bit beta_k at B bits. --mutate=nu: the exact answer at delta + 1e-20; L_W must fail."""
import sys
import json
import math
import mpmath as mp
import sympy as sp
from flint import fmpq

sys.argv, ARGV = sys.argv[:1], sys.argv
import model_rec as mr  # noqa: E402  (its module-level argv parsing must not see ours)

MUT = next((x.split("=")[1] for x in ARGV if x.startswith("--mutate=")), "")
B = 106
S = mr.S
NS, DELTAS, AS = (100, 200, 400, 800), ((1, 3), (1, 1000)), (1, 8, 50)


def sym_check():
    w, nu, s, Wp, W = sp.symbols("w nu s Wp W")
    z = 1 / (1 + w)
    lhs = z * (1 - z) * Wp / sp.diff(z, w) + nu * W      # z(1-z) Y_z + nu Y with Y_z = Y_w dw/dz
    ok1 = sp.simplify(lhs - (-(w * Wp - nu * W))) == 0    # equals -(w Y_w - nu Y)
    G = 1 / ((z - 1) ** 2 + s ** 2)
    ok2 = sp.simplify(-G + (1 + w) ** 2 / (w ** 2 + s ** 2 * (1 + w) ** 2)) == 0
    print(f"sympy: z(1-z) Y_z + nu Y = -(w Y_w - nu Y): {ok1}; F(w) closed form: {ok2}", flush=True)
    return ok1 and ok2


def ftilde_exact(K):
    s2 = S * S
    c1, c2 = 2 * s2, 1 + s2
    Nm = [fmpq(1), fmpq(2), fmpq(1)]
    F = []
    for k in range(K + 1):
        v = -(Nm[k] if k < 3 else fmpq(0))
        if k >= 1:
            v -= c1 * F[k - 1]
        if k >= 2:
            v -= c2 * F[k - 2]
        F.append(v / s2)
    return F


def ftilde_b(K):
    mp.mp.prec = B
    s2 = mr.q2m(S * S)
    c1, c2 = mr.q2m(2 * S * S), mr.q2m(1 + S * S)
    Nm = [mp.mpf(1), mp.mpf(2), mp.mpf(1)]
    F = []
    for k in range(K + 1):
        v = -(Nm[k] if k < 3 else mp.mpf(0))
        if k >= 1:
            v -= c1 * F[k - 1]
        if k >= 2:
            v -= c2 * F[k - 2]
        F.append(v / s2)
    return F


def main():
    mut = MUT == "nu"
    if not sym_check():
        sys.exit(1)
    rows = []
    for N in NS:
        Fq = ftilde_exact(N)
        for d in DELTAS:
            dq = fmpq(*d)
            dref = dq + (fmpq(1, 10 ** 20) if mut else 0)
            beta = [Fq[k] / (k - (N + dref)) for k in range(N + 1)]
            mp.mp.prec = B
            Fb = ftilde_b(N)
            db = mr.q2m(dq)
            betab = [Fb[k] / (mp.mpf(k - N) - db) for k in range(N + 1)]
            mp.mp.prec = 600
            bN = mr.q2m(beta[N])
            relW = float(abs(betab[N] - bN) / abs(bN))
            LW = math.log10(relW) + B * math.log10(2) if relW else -99.0
            for a in AS:
                ident = None
                yconv = None
                if not mut:
                    yN = mr.exact_y(mr.exact_f(N, a), N, N + dq)[N]
                    sm = sum((fmpq(1 + a) ** k) * math.comb(N - 1, k - 1) * beta[k] for k in range(1, N + 1))
                    ident = sm == yN
                    mp.mp.prec = B
                    acc = mp.mpf(0)
                    for k in range(1, N + 1):
                        acc += mp.mpf(1 + a) ** k * math.comb(N - 1, k - 1) * betab[k]
                    mp.mp.prec = 600
                    yq = mr.q2m(yN)
                    rc = float(abs(acc - yq) / abs(yq))
                    yconv = math.log10(rc) + B * math.log10(2) if rc else -99.0
                r = dict(N=N, delta=str(dq), a=a, L_W=LW, identity=ident, L_conv=yconv)
                print(json.dumps(r), flush=True)
                rows.append(r)
    lw_ok = all(r["L_W"] <= math.log10(r["N"]) + 1 for r in rows)
    print(f"route W (L_W <= log10 N + 1): {'PASS' if lw_ok else 'FAIL'}; worst L_W - log10 N "
          f"{max(r['L_W'] - math.log10(r['N']) for r in rows):.2f}", flush=True)
    if mut:
        print("control --mutate=nu: L_W must FAIL:", "OK" if not lw_ok else "NOT FIRED")
        sys.exit(0 if not lw_ok else 1)
    id_ok = all(r["identity"] for r in rows)
    print(f"identity y_N = sum (1+a)^k C(N-1,k-1) beta_k (exact): {'PASS' if id_ok else 'FAIL'}")
    print("L_conv (reported): " + ", ".join(f"N {r['N']} d {r['delta']} a {r['a']}: {r['L_conv']:.2f}" for r in rows))
    o = next((x.split("=", 1)[1] for x in ARGV if x.startswith("--out=")), None)
    if o:
        with open(o, "w") as fh:
            json.dump(dict(rows=rows, route_W=lw_ok, identity=id_ok), fh, indent=1)
    ok = lw_ok and id_ok
    print("ALL", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
