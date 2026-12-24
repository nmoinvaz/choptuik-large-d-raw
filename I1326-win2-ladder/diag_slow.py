"""Where the Newton step goes in the phase that gains a factor of 4: STATE RATIOS.json D M KF ITERS THREADS OUT.npz
Full steps in double-double on the bordered system of ladder_reduce.Reduced, then, per step, the largest harmonic of each block of the
step and of the residual. The blocks of the step are p1, c0, p m c at each node, m_h."""
import json
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp
import numpy as np
from multidouble import DDLu
from ladder_reduce import C, Reduced, approach, move, with_tail
from ladder_solve import setup
from octo_corrector import load_o, save_o

mp.mp.dps = 60
path, rpath, D, M, kf, iters, threads, out = sys.argv[1:]
M, kf, iters, threads = int(M), int(kf), int(iters), int(threads)
z8, meta = load_o(path)
if M != int(meta["M"]):
    from ladder_reduce import resample_s
    z8, meta = resample_s(z8, int(meta["M"]), M, len(meta["nodes"])), dict(meta, M=M)
K = len(meta["nodes"])
ratios = json.load(open(rpath))[D]
z, q = with_tail([C(np.array(p)) for p in z8[:4]], M, 5, 23, ratios, None)
tie = {n: v for n, v in q.items() if n > kf}
th = np.pi * np.arange(M) / M
names = ["p1", "c0"] + [f"{f}{b}" for b in range(K) for f in "pmc"] + ["mh"]
odd = {n: n != "c0" and not n.startswith("c") for n in names}


def harmonics(v, name):
    ns = np.arange(1 if odd[name] else 0, M, 2)
    c = np.abs(2.0 / M * (v @ np.cos(np.outer(th, ns)) + 1j * (v @ np.sin(np.outer(th, ns)))))
    return ns, c


def blocks(v):
    """the two largest (size, block, harmonic) over the blocks of v, and Delta's part"""
    out = []
    for i, name in enumerate(names):
        ns, c = harmonics(v[M * i:M * (i + 1)], name)
        out += [(float(a), name, int(n)) for a, n in zip(c, ns)]
    return ", ".join(f"{a:.1e} {name} n={n}" for a, name, n in sorted(out, reverse=True)[:3])


print(f"{path}: M {M}, K {K}, kf {kf}", flush=True)
r_ = {n: complex(*ratios[str(n)]) for n in range(7, 24, 2)}
print("tail quotients r_n / r_(n-2): " + " ".join(f"q{n} {r_[n] / r_[n - 2]:.4f}" for n in range(9, 24, 2)), flush=True)
c = setup(meta, D, kf, 500, threads, z[0])
c.tie_tail(tie)
z, nF, ok = approach(c, z, None, kf + 1, 1e-10, False)
c = setup(meta, D, kf, 500, threads, z[0])
c.tie_tail(tie)
r = Reduced(c, z, None, kf + 1)
L, k = c.L, kf + 1
s, t = (np.zeros(k), np.zeros(k)), np.zeros(k)
for it in range(iters):
    f = r.F(z, s)
    g = r.along(z) - t
    g = np.where(np.abs(g) <= 1e-16, 0.0, g)
    d = DDLu(*r.border(z)).solve(C(-np.append(np.asarray(f[0]), g)), C(-np.append(np.asarray(f[1]), 0 * g)))
    dh = np.asarray(d[0])
    res = np.asarray(f[0])
    chunk = [(float(np.abs(res[M * (3 * b + e):M * (3 * b + e + 1)]).max()), f"block {b} eq {e}") for b in range(K + 1) for e in range(3)]
    print(f"it {it}: max |F| {np.abs(res).max():.1e}; " + ", ".join(f"{v:.1e} {n}" for v, n in sorted(chunk, reverse=True)[:3]), flush=True)
    print(f"it {it}: step: {blocks(dh[:L - 1])}; Delta {abs(dh[L - 1]):.1e}; s {np.abs(dh[L:]).max():.1e}", flush=True)
    z = move(z, dh[:L], np.asarray(d[1])[:L])
    s = (s[0] + dh[L:], s[1] + np.asarray(d[1])[L:])
save_o(out, [np.asarray(p) for p in z] + [np.zeros(L)] * 4, dict(meta, D=float(D), D_str=D))
