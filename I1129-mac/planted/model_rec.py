"""#1129, step 1's start: the scalar model of the band-1 resonance. Criteria M1-M5 and the control are in ../README.md
(written 2026-11-30 16:07 UTC, amended 16:14 and 16:17 UTC, all before any run of this script).
    model_rec.py [--mutate=nu] [--quick] [--out=OUT.json]
Model: z(1-z) Y_z + nu Y = G(z), G = 1/((z-1)^2 + s^2). The map t = (1-z)/(1+az) gives t(1-t) Y_t - nu Y = F(t),
F = -G(z(t)) = -(1+at)^2 / ((1+a)^2 t^2 + s^2 (1+at)^2) (both checked with sympy here), and per order
(k - nu) y_k = (k-1) y_{k-1} + f_k, nu = N + delta. Homogeneous solution (t/(1-t))^nu, so h_k/h_{k-1} = (k-1)/(k-nu).
F's poles sit at |t| = R_t = s / sqrt((1+a)^2 + a^2 s^2).
Exact answer: y_N in rationals (python-flint fmpq). Forward route at B bits: f_k and delta rounded to B bits, and
k - nu formed as (k - N) - delta (so the near-resonance factor carries its own rounding, not N's).
P = log10 max_{1<=m<=N} |h_N/h_m| e_m / |y_N|, e_m = max(|(m-1) y_{m-1}|, |f_m|) / |m - nu| (first-order amplification
of a rounding at order m). L_X = log10(rel error of route X / 2^-B).
M1 mechanism: -1.5 <= L_fw - P <= 1.5 in every case with P >= 5.
M2 Cauchy circle: L_C = min over rho = 1 - c/N of log10(max_{|t| = rho R_t} |Y| (rho R_t)^-N / |y_N|), Y from the
   coefficients at 600 bits to K = ceil(46 N / c) by an FFT. Reported (expectation L_C <= log10(e N) + 2).
M3 backward with matching: forward to k_0 = N - W (W = ceil(3 N R_t) + 10), backward from y_N = 0 and from the
   homogeneous y_N = 1 to k_0, y_N = mismatch / sensitivity. |L_bw - L_fw| <= 1.5 in every case with P >= 5.
M4 brute force: forward at B' = 106 + ceil(3.33 (L_fw + 2)) bits gives rel error <= 10 x 2^-106.
M5 the lever: for each (N, delta) with L_fw(a=1) >= 5: L_fw(1) - L_fw(8) >= 1 and L_fw(8) - L_fw(50) >= -1, and over the
   a with L_fw >= 5, max/min of L_fw / (N R_t) <= 2.
Control --mutate=nu: the exact answer is that of delta + 1e-40; M1 must FAIL (only M1 is run).
Exit 0 iff M1, M3, M4, M5 pass; under --mutate=nu, exit 0 iff M1 fails."""
import sys
import json
import math
import time
import numpy as np
import mpmath as mp
import sympy as sp
from flint import fmpq

MUT = next((x.split("=")[1] for x in sys.argv if x.startswith("--mutate=")), "")
B = 300
S = fmpq(3, 20)
AS = (1, 8, 50)
NS = (100,) if "--quick" in sys.argv else (100, 200, 400, 800)
DELTAS = ((1, 3), (1, 1000))
CS = (1, 2, 4, 8, 16, 64)


def sym_check():
    t, a, nu, s, Wp, W = sp.symbols("t a nu s Wp W")
    z = (1 - t) / (1 + a * t)
    dtdz = 1 / sp.diff(z, t)
    lhs = z * (1 - z) * Wp * dtdz + nu * W          # z(1-z) Y_z + nu Y with Y_z = W'(t) dt/dz
    ok1 = sp.simplify(lhs + (t * (1 - t) * Wp - nu * W)) == 0
    G = 1 / ((z - 1) ** 2 + s ** 2)
    F = -(1 + a * t) ** 2 / ((1 + a) ** 2 * t ** 2 + s ** 2 * (1 + a * t) ** 2)
    ok2 = sp.simplify(-G - F) == 0
    print(f"sympy: map gives t(1-t) Y_t - nu Y = -G: {ok1}; F closed form: {ok2}", flush=True)
    return ok1 and ok2


def exact_f(K, a):
    a = fmpq(a)
    D0, D1, D2 = S * S, 2 * a * S * S, (1 + a) ** 2 + a * a * S * S
    Nm = [fmpq(1), 2 * a, a * a]
    q = []
    for k in range(K + 1):
        v = Nm[k] if k < 3 else fmpq(0)
        if k >= 1:
            v -= D1 * q[k - 1]
        if k >= 2:
            v -= D2 * q[k - 2]
        q.append(v / D0)
    return [-x for x in q]


def exact_y(f, N, nu):
    y = [-f[0] / nu]
    for k in range(1, N + 1):
        y.append(((k - 1) * y[-1] + f[k]) / (k - nu))
    return y


def q2m(x):
    return mp.mpf(int(x.p)) / int(x.q)


def fwd(fm, N, dm, upto=None):
    """forward recurrence at the current precision; fm, dm already rounded; returns the list y_0..y_upto"""
    upto = N if upto is None else upto
    y = [fm[0] / (mp.mpf(-N) - dm)]                  # (0 - nu) y_0 = f_0
    for k in range(1, upto + 1):
        y.append(((k - 1) * y[-1] + fm[k]) / (mp.mpf(k - N) - dm))
    return y


def route_fw(fq, N, dq, bits):
    mp.mp.prec = bits
    fm = [q2m(x) for x in fq[:N + 1]]
    dm = q2m(dq)
    return fwd(fm, N, dm)[N]


def route_bw(fq, N, dq, bits, k0):
    mp.mp.prec = bits
    fm = [q2m(x) for x in fq[:N + 1]]
    dm = q2m(dq)
    yf = fwd(fm, N, dm, k0)[k0]
    yb, g = mp.mpf(0), mp.mpf(1)
    for k in range(N, k0, -1):
        d = mp.mpf(k - N) - dm
        yb = (d * yb - fm[k]) / (k - 1)
        g = d * g / (k - 1)
    return (yf - yb) / g


def lc(a, N, dq, Rt):
    """M2: min over c of log10(max|Y| r^-N / |y_N|) on |t| = (1 - c/N) R_t"""
    mp.mp.prec = 600
    Kmax = math.ceil(46 * N / min(CS))
    af, s = mp.mpf(a), q2m(S)
    D0, D1, D2 = s * s, 2 * af * s * s, (1 + af) ** 2 + af * af * s * s
    Nm = [mp.mpf(1), 2 * af, af * af]
    q = []
    for k in range(Kmax + 1):
        v = Nm[k] if k < 3 else mp.mpf(0)
        if k >= 1:
            v -= D1 * q[k - 1]
        if k >= 2:
            v -= D2 * q[k - 2]
        q.append(v / D0)
    y = fwd([-x for x in q], N, q2m(dq), Kmax)
    yN = abs(y[N])
    out = {}
    for c in CS:
        r = (1 - mp.mpf(c) / N) * mp.mpf(Rt)
        K = math.ceil(46 * N / c)
        ck, rk = np.empty(K + 1), mp.mpf(1)
        for k in range(K + 1):
            ck[k] = float(y[k] * rk)
            rk *= r
        M = 1 << (2 * (K + 1) - 1).bit_length()
        Y = np.fft.ifft(np.concatenate([ck, np.zeros(M - K - 1)])) * M
        out[c] = float(mp.log10(mp.mpf(float(np.abs(Y).max()))) - N * mp.log10(r) - mp.log10(yN))
    cbest = min(out, key=out.get)
    return out[cbest], cbest, out


def case(N, dq, a, mut):
    t0 = time.time()
    Rt = float(S) / math.sqrt((1 + a) ** 2 + a * a * float(S) ** 2)
    nu = N + dq
    f = exact_f(N, a)
    yref = exact_y(f, N, nu + (fmpq(1, 10 ** 40) if mut else 0))
    mp.mp.prec = 600
    ym = [q2m(v) for v in yref]
    fmq = [q2m(v) for v in f]
    nuq = q2m(nu)
    yN = ym[N]
    logH, acc = [0.0] * (N + 1), mp.mpf(0)
    for m in range(N, 0, -1):
        logH[m] = float(acc)
        acc += mp.log10(abs(mp.mpf(m - 1) / (m - nuq)))
    em = [max(abs((m - 1) * ym[m - 1]), abs(fmq[m])) / abs(m - nuq) for m in range(1, N + 1)]
    Pm = [logH[m] + float(mp.log10(em[m - 1])) for m in range(1, N + 1)]
    P = max(Pm) - float(mp.log10(abs(yN)))
    mpeak = 1 + Pm.index(max(Pm))

    def L(y, bits):
        mp.mp.prec = 600
        e = abs(y - yN) / abs(yN)
        return float(mp.log10(e)) + bits * math.log10(2) if e else -99.0

    r = dict(N=N, delta=str(dq), a=a, R_t=Rt, NR=N * Rt, P=P, m_peak=mpeak)
    r["L_fw"] = L(route_fw(f, N, dq, B), B)
    if not mut:
        W = math.ceil(3 * N * Rt) + 10
        k0 = max(1, N - W)
        r["k0"] = k0
        r["L_bw"] = L(route_bw(f, N, dq, B, k0), B)
        Bp = 106 + math.ceil(3.33 * (r["L_fw"] + 2))
        mp.mp.prec = 600
        yb = route_fw(f, N, dq, Bp)
        mp.mp.prec = 600
        r["Bp"] = Bp
        r["rel_Bp"] = float(abs(yb - yN) / abs(yN))
        r["L_C"], r["c_best"], r["L_C_by_c"] = lc(a, N, dq, Rt)
    r["sec"] = time.time() - t0
    print(json.dumps(r), flush=True)
    return r


def main():
    mut = MUT == "nu"
    if not sym_check():
        print("sympy check FAILED")
        sys.exit(1)
    rows = [case(N, fmpq(*d), a, mut) for N in NS for d in DELTAS for a in AS]
    big = [r for r in rows if r["P"] >= 5]
    m1 = all(-1.5 <= r["L_fw"] - r["P"] <= 1.5 for r in big)
    print(f"M1 mechanism (|L_fw - P| <= 1.5 over {len(big)} cases with P >= 5): {'PASS' if m1 else 'FAIL'}; worst "
          f"{max((abs(r['L_fw'] - r['P']) for r in big), default=0):.2f}", flush=True)
    if mut:
        print("control --mutate=nu: M1 must FAIL:", "OK" if not m1 else "NOT FIRED")
        sys.exit(0 if not m1 else 1)
    m3 = all(abs(r["L_bw"] - r["L_fw"]) <= 1.5 for r in big)
    m4 = all(r["rel_Bp"] <= 10 * 2.0 ** -106 for r in rows)
    m5, notes = True, []
    for N in NS:
        for d in DELTAS:
            g = {r["a"]: r for r in rows if r["N"] == N and r["delta"] == str(fmpq(*d))}
            if g[1]["L_fw"] < 5:
                continue
            ok = g[1]["L_fw"] - g[8]["L_fw"] >= 1 and g[8]["L_fw"] - g[50]["L_fw"] >= -1
            rat = [g[a]["L_fw"] / g[a]["NR"] for a in AS if g[a]["L_fw"] >= 5]
            ok &= len(rat) < 2 or max(rat) / min(rat) <= 2
            m5 &= ok
            notes.append(f"N {N} delta {fmpq(*d)}: L_fw " + ", ".join(f"a {a}: {g[a]['L_fw']:.2f} (L/NR "
                                                                      f"{g[a]['L_fw'] / g[a]['NR']:.3f})" for a in AS) + f": {'PASS' if ok else 'FAIL'}")
    print(f"M2 Cauchy circle (reported): L_C " + ", ".join(f"N {r['N']} d {r['delta']} a {r['a']}: {r['L_C']:.2f} "
                                                         f"(c {r['c_best']}, log10(eN) {math.log10(math.e * r['N']):.2f})"
                                                         for r in rows))
    print(f"M3 backward with matching (|L_bw - L_fw| <= 1.5): {'PASS' if m3 else 'FAIL'}; worst "
          f"{max((abs(r['L_bw'] - r['L_fw']) for r in big), default=0):.2f}")
    print(f"M4 brute force (rel at B' <= 10 x 2^-106): {'PASS' if m4 else 'FAIL'}; worst rel "
          f"{max(r['rel_Bp'] for r in rows):.2e}")
    print("M5 the lever:", "PASS" if m5 else "FAIL")
    for n in notes:
        print("  " + n)
    o = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--out=")), None)
    if o:
        with open(o, "w") as fh:
            json.dump(dict(rows=rows, M1=m1, M3=m3, M4=m4, M5=m5), fh, indent=1)
    ok = m1 and m3 and m4 and m5
    print("ALL", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
