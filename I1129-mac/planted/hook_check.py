"""#1129: checks of the b_0 hook in mob1129h/mobius_mp.py against the original mob1129/mobius_mp.py, on a small case
(D 12, N 5, M 8, a 2, K 16, mpmath at 60 digits, synthetic horizon data). Exit 0 iff all pass.
  H1 without B0K the hooked module gives the original series bit for bit;
  H2 B0K=1 gives it to <= 1e-55 relative at every order (not bit for bit: X_N's entries come from an extra-precision
     solve and carry bits beyond the working precision, which the multiplication by 1 rounds; the script counts them);
  H3 B0K=0: orders < N bit for bit, order N exactly 0 in every field, orders > N moved;
  H4 band 1 is linear in kappa: (y_2 - y_1) + (y_0 - y_1) <= 1e-50 relative at orders N..2N-2, and > 1e-30 at 2N-1,
     the first order where products of two band-1 terms enter (c U_t: order N times the t^(N-1) of U_t), so the check
     must be able to see nonlinearity;
  H5 at kappa 0 and 2 the q_N the recurrence used equals q_N formed directly from the series (provisional U_N, V_N
     from Q_N = U_N - V_N), <= 1e-50 relative;
  H6 at kappa 0 and 2 c_(N+1) satisfies h_0 (N+1) c_(N+1) = -G_N/2 - h_1 N c_N - h_2 (N-1) c_(N-1), <= 1e-50 relative.
Controls: --mutate=q skips the hook's q_N recompute (H5 must fail); --mutate=c skips its c_(N+1) recompute (H6 must
fail). H4 cannot see either: an unscaled q_N or c_(N+1) still leaves the series affine in kappa."""
import sys
import os
import importlib.util
import numpy as np
import mpmath as mp

S = "/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad"
mp.mp.dps = 60
D, M, a, K = 12.0, 8, 2, 16
N = 5
FL = ("U", "V", "X", "c", "G")


def load(path, name):
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


src = open(S + "/mob1129h/mobius_mp.py").read()
mut = [x.split("=", 1)[1] for x in sys.argv[1:] if x.startswith("--mutate=")]
hooked = S + "/mob1129h/mobius_mp.py"
if mut:
    if mut[0] == "q":
        o_ = "                q[k] = (UU + zVV) / 2 - cUV\n                U[k], V[k] = Uf, Vf\n"
        assert src.count(o_) == 1
        src = src.replace(o_, "                U[k], V[k] = Uf, Vf\n")
    elif mut[0] == "c":
        o_ = "                c[k + 1] = s / (h[0] * (k + 1))\n                print(f\"b0 hook"
        assert src.count(o_) == 1
        src = src.replace(o_, "                print(f\"b0 hook")
    else:
        sys.exit("unknown mutation")
    hooked = S + "/mob1129h/_mut.py"
    open(hooked, "w").write(src)
    print("mutation:", mut[0])


def run(mod_path, kappa):
    if kappa is None:
        os.environ.pop("B0K", None)
    else:
        os.environ["B0K"] = kappa
    m = load(mod_path, "mob_h_" + str(kappa))
    o = m.make(D, M, a, backend="mp", ks=K)
    Q0 = np.array([mp.mpf("0.3") * (1 + mp.mpf("0.1") * mp.cos(2 * mp.pi * i / M)) for i in range(M)], dtype=object)
    o.horizon(Q0, 2 * mp.pi / mp.mpf("3.4"))
    os.environ.pop("B0K", None)
    return o


def same(s1, s2, ks):
    return all(s1[f][k][i] == s2[f][k][i] for f in FL for k in ks for i in range(M))


def lg(x):
    return float(mp.log10(x)) if x else -999.0


ref = run(S + "/mob1129/mobius_mp.py", None).series
h1 = same(run(hooked, None).series, ref, range(K + 1))
print("H1 no B0K, bit for bit:", "PASS" if h1 else "FAIL")
y1 = run(hooked, "1").series
w2 = 0
for f in FL:
    for k in range(K + 1):
        sc = max(abs(ref[f][k][i]) for i in range(M)) or 1
        w2 = max(w2, max(abs(y1[f][k][i] - ref[f][k][i]) for i in range(M)) / sc)
extra = sum(1 for i in range(M) if +ref["X"][N][i] != ref["X"][N][i])
h2 = w2 <= mp.mpf(10) ** -55
print(f"H2 B0K=1: worst relative gap 1e{lg(w2):.1f}; X_N entries with bits beyond prec {mp.mp.prec}: {extra} of {M}:",
      "PASS" if h2 else "FAIL")
o0 = run(hooked, "0")
y0 = o0.series
h3a = same(y0, ref, range(N))
h3b = all(y0[f][N][i] == 0 for f in FL for i in range(M))
h3c = not same(y0, ref, range(N + 1, K + 1))
print("H3 B0K=0: orders < N bit for bit", "PASS" if h3a else "FAIL", "| order N zero", "PASS" if h3b else "FAIL",
      "| orders > N moved", "PASS" if h3c else "FAIL")
o2 = run(hooked, "2")
y2 = o2.series


def nl(k):
    w = 0
    for f in FL:
        sc = max(abs(ref[f][k][i]) for i in range(M)) or 1
        dd = max(abs((y2[f][k][i] - ref[f][k][i]) + (y0[f][k][i] - ref[f][k][i])) for i in range(M))
        mv = max(abs(y0[f][k][i] - ref[f][k][i]) for i in range(M))
        w = max(w, dd / max(mv, sc * mp.mpf(10) ** -55))
    return w


lin = max(nl(k) for k in range(N, 2 * N - 1))
at2N = nl(2 * N - 1)
h4 = lin <= mp.mpf(10) ** -50 and at2N > mp.mpf(10) ** -30
print(f"H4 linearity: worst over orders N..2N-2 1e{lg(lin):.1f}; at 2N-1 1e{lg(at2N):.1f}:", "PASS" if h4 else "FAIL")


def q_direct(o):
    s = o.series
    U = [s["U"][j] for j in range(N + 1)]
    V = [s["V"][j] for j in range(N + 1)]
    Qn = s["U"][N] - s["V"][N]
    U[N] = Qn / 2
    V[N] = -Qn / 2
    c = s["c"]
    z = o.z

    def cv(A, B, k):
        return sum((A[j] * B[k - j] for j in range(1, k + 1)), A[0] * B[k])
    VV = [cv(V, V, k) for k in range(N + 1)]
    UV = [cv(U, V, k) for k in range(N + 1)]
    zVV = sum((z[j] * VV[N - j] for j in range(1, N + 1)), z[0] * VV[N])
    cUV = sum((c[j] * UV[N - j] for j in range(1, N + 1)), c[0] * UV[N])
    return (cv(U, U, N) + zVV) / 2 - cUV


def rel(x, y):
    sc = max(max(abs(v) for v in np.atleast_1d(y)), mp.mpf(10) ** -300)
    return max(abs(u - v) for u, v in zip(np.atleast_1d(x), np.atleast_1d(y))) / sc


h5w = max(rel(o.q[N], q_direct(o)) for o in (o0, o2))
q0w = rel(o0.q[N], q_direct(run(S + "/mob1129/mobius_mp.py", None)))
h5 = h5w <= mp.mpf(10) ** -50
print(f"H5 q_N against the direct form, kappa 0 and 2: 1e{lg(h5w):.1f} (kappa 0's q_N against the unhooked q_N: "
      f"1e{lg(q0w):.1f}):", "PASS" if h5 else "FAIL")


def c_res(o):
    s, h = o.series, o.h
    lhs = h[0] * (N + 1) * s["c"][N + 1]
    rhs = -s["G"][N] / 2 - h[1] * N * s["c"][N] - h[2] * (N - 1) * s["c"][N - 1]
    return rel(lhs, rhs)


h6w = max(c_res(o) for o in (o0, o2))
h6 = h6w <= mp.mpf(10) ** -50
print(f"H6 c_(N+1) equation, kappa 0 and 2: 1e{lg(h6w):.1f}:", "PASS" if h6 else "FAIL")
ok = h1 and h2 and h3a and h3b and h3c and h4 and h5 and h6
print("hook_check:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
