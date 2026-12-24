"""The phase of a solve that gains a factor of 4: STATE RATIOS.json D M KF THREADS OUT
Newton on the bordered system of ladder_reduce.Reduced from the held approach. It takes iterations 0 to 2 at full length, then at the
state after them compares one full step with one of twice the length, then doubles the step whenever two successive steps have the
ratio 0.5 and |F| the ratio 0.25. A doubled step lands between the pair of roots, where Newton's step is worthless, so from there it moves
along that step by the root's distance, the earlier distance times sqrt(|F| now / |F| then), with the sign that gives less |F|. Each step is kept in OUT.npz (dh0, dh1, ...), the last state in OUT_state.npz."""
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
path, rpath, D, M, kf, threads, out = sys.argv[1:]
M, kf, threads = int(M), int(kf), int(threads)
z8, meta = load_o(path)
if M != int(meta["M"]):
    from ladder_reduce import resample_s
    z8, meta = resample_s(z8, int(meta["M"]), M, len(meta["nodes"])), dict(meta, M=M)
K = len(meta["nodes"])
ratios = json.load(open(rpath))[D]
z, q = with_tail([C(np.array(p)) for p in z8[:4]], M, 5, 23, ratios, None)
tie = {n: v for n, v in q.items() if n > kf}
th = np.pi * np.arange(M) / M
names = ["p1", "c0"] + [f"{f} node{b}" for b in range(K) for f in "pmc"] + ["mh"]


def entries(v):
    """the harmonics of v's blocks, as {(block, n): coefficient}"""
    out = {}
    for i, name in enumerate(names):
        ns = np.arange(0 if name.startswith("c") else 1, M, 2)
        c = 2.0 / M * (v[M * i:M * (i + 1)] @ np.cos(np.outer(th, ns)) + 1j * (v[M * i:M * (i + 1)] @ np.sin(np.outer(th, ns))))
        out.update({(name, int(n)): complex(a) for n, a in zip(ns, c)})
    return out


print(f"{path}: M {M}, hmob {meta.get('hmob')}, kf {kf}", flush=True)
c = setup(meta, D, kf, 500, threads, z[0])
c.tie_tail(tie)
z, nF, ok = approach(c, z, None, kf + 1, 1e-10, False)
c = setup(meta, D, kf, 500, threads, z[0])
c.tie_tail(tie)
r = Reduced(c, z, None, kf + 1)
L, k = c.L, kf + 1
s = (np.zeros(k), np.zeros(k))


def residual(z, s):
    f = r.F(z, s)
    return f, float(np.abs(np.asarray(f[0])).max())


def newton_step(z, f):
    g = r.along(z)
    g = np.where(np.abs(g) <= 1e-16, 0.0, g)
    return DDLu(*r.border(z)).solve(C(-np.append(np.asarray(f[0]), g)), C(-np.append(np.asarray(f[1]), 0 * g)))


def take(z, s, d, a):
    dh, dl = np.asarray(d[0]), np.asarray(d[1])
    return move(z, a * dh[:L], a * dl[:L]), (s[0] + a * dh[L:], s[1] + a * dl[L:])


f, nF = residual(z, s)
prev, steps, doubled = None, {}, False
for it in range(30):
    d = newton_step(z, f)
    dh = np.asarray(d[0])[:L - 1]
    steps[f"dh{it}"] = dh
    big = float(np.abs(r.w[:L - 1] * dh).max())
    line = f"it {it}: |F| {nF:.1e}, step {big:.1e}"
    ratio = off = None
    if prev is not None:
        ratio = float(dh @ prev[0] / (prev[0] @ prev[0]))
        off = float(np.linalg.norm(dh - ratio * prev[0]) / np.linalg.norm(dh))
        line += f", {ratio:.4f} of the last (off that line {off:.1e}), |F| {nF / prev[1]:.4f} of the last"
    a, vertex = 1.0, doubled
    if vertex:
        a = 2.0 * prev[2] * float(np.sqrt(nF / prev[1])) / big
        both = [(residual(*take(z, s, d, b))[1], b) for b in (a, -a)]
        print(f"  at the vertex, to sqrt(F / F before) of the distance before: |F| {nF:.1e} -> " + ", ".join(f"{v:.1e}" for v, b in both), flush=True)
        a = min(both)[1]
    if it >= 3 and not doubled and ratio is not None and abs(ratio - 0.5) <= 0.005 and abs(nF / prev[1] - 0.25) <= 0.0025:
        a = 2.0
    if it == 3:
        for b in (1.0, 2.0):
            zb, sb = take(z, s, d, b)
            print(f"  at the state after iteration 2, {b:g} x the step: |F| {nF:.1e} -> {residual(zb, sb)[1]:.1e}", flush=True)
        ce, cp = entries(dh), entries(prev[0])
        top = sorted(ce, key=lambda key: -abs(ce[key]))[:12]
        print("  largest harmonics of step 3 (block, n: size, over step 2's): "
              + "; ".join(f"{key[0]} n={key[1]}: {abs(ce[key]):.1e} {(ce[key] / cp[key]).real:.4f}" for key in top), flush=True)
    z, s = take(z, s, d, a)
    f, new = residual(z, s)
    print(line + f"; taken {a:g} x, |F| then {new:.1e}", flush=True)
    prev, nF, doubled = (dh, nF, big), new, a == 2.0
    np.savez(out + ".npz", **steps)
    save_o(out + "_state.npz", [np.asarray(p) for p in z] + [np.zeros(L)] * 4, dict(meta, D=float(D), D_str=D))
    if nF <= 1e-28:
        break
