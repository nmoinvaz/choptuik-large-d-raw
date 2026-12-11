#!/usr/bin/env python3
"""#1153 cont384: does a node block's change with D look like a shift in ln x? Stored states only, no solve.

    python3 -I shift_diag.py S1.npz S2.npz S3.npz S4.npz [--hp DIR] [--out FILE.md]    (D ascending; M, nodes equal)
    python3 -I shift_diag.py --selftest [--mutate=lin]

Per node i and consecutive pair (D_a, D_b): the least-squares delta of z_b - z_a = delta g_i over all theta points of the fields
p, m, a, c, with g_i = d w / d ln x the three-point derivative of the stored profiles across the neighbouring nodes
(w = p/x, m/x, a, c). R2 = 1 - |resid|^2 / |z_b - z_a|^2. The leave-one-out line predicts the first state from the other three
(parabola in D) and fits its error against g_i the same way: delta and the share of the error's squared norm that g_i explains.
--selftest plants w_D(ln x) = f(ln x + s D) on the stored nodes and checks that delta = s dD is recovered by the median over nodes to 2%; --mutate=lin
takes g from x instead of ln x and fails (exit 1).
"""
import json, os, sys
import numpy as np

arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HP = os.path.expanduser(arg("--hp", "~/Source/choptuik-1153-nh/hp"))
sys.path.insert(0, HP)
from near_null import layout  # noqa: E402

FIELDS = ("p", "m", "a", "c")


def load(p):
    z = np.load(p, allow_pickle=True)
    m = json.loads(str(z["meta"]))
    return np.asarray(z["zh"], dtype=float), int(m["M"]), list(m["nodes"]), float(m["D"])


def profiles(zh, M, nodes):
    """w[field][i] = profile of node i (p, m divided by x)"""
    K = len(nodes)
    lay = {n: s for n, s, _ in layout(M, K)}
    w = {}
    for f in FIELDS:
        rows = [zh[lay[f"node{i}.{f}"]:lay[f"node{i}.{f}"] + M] for i in range(K)]
        w[f] = np.array([r / nodes[i] if f in "pm" else r for i, r in enumerate(rows)])
    return w


def deriv(w, nodes, lin=False):
    """three-point derivative across nodes of w (rows) in ln x (or x with lin), at nodes 1..K-2"""
    L = np.array(nodes) if lin else np.log(nodes)
    g = np.zeros_like(w)
    for i in range(1, len(L) - 1):
        a, b = L[i - 1] - L[i], L[i + 1] - L[i]
        g[i] = (-b / (a * (a - b))) * w[i - 1] - (1 / a + 1 / b) * w[i] + (a / (b * (a - b))) * w[i + 1]
    return g


def fit(dz, g):
    """(delta, share of |dz|^2 explained) of dz = delta g"""
    n = float(g @ g)
    if n == 0:
        return 0.0, 0.0
    d = float(dz @ g) / n
    return d, 1 - float(np.sum((dz - d * g) ** 2)) / max(float(dz @ dz), 1e-300)


def run(ws, Ds, nodes, lin=False):
    """rows (i, x, [delta_k, R2_k for each consecutive pair], loo delta, loo share); ws ascending in D"""
    gs = {f: deriv(np.mean([w[f] for w in ws], axis=0), nodes, lin) for f in FIELDS}
    cat = lambda w, i, ix=None: np.concatenate([w[f][i] for f in FIELDS])  # noqa: E731
    rows = []
    for i in range(1, len(nodes) - 1):
        g = np.concatenate([gs[f][i] for f in FIELDS])
        r = [i, nodes[i]]
        for a in range(len(ws) - 1):
            r += list(fit(cat(ws[a + 1], i) - cat(ws[a], i), g))
        # parabola in D through states 1..3 evaluated at D_0
        u = [cat(ws[k], i) for k in (1, 2, 3)]
        D1, D2, D3 = Ds[1:4]
        pred = sum(u[j] * np.prod([(Ds[0] - [D1, D2, D3][k]) / ([D1, D2, D3][j] - [D1, D2, D3][k]) for k in range(3) if k != j]) for j in range(3))
        r += list(fit(cat(ws[0], i) - pred, g))
        rows.append(r)
    return rows


def table(rows, Ds):
    h = "| node | x | " + " | ".join(f"d {Ds[a]:.3f}->{Ds[a+1]:.3f}, R2" for a in range(len(Ds) - 1)) + f" | LOO error at {Ds[0]:.3f}: delta, share |"
    out = [h, "|---|---|" + "---|" * len(Ds)]
    for r in rows:
        cells = [f"{r[2+2*a]:+.3e}, {r[3+2*a]:.3f}" for a in range(len(Ds) - 1)]
        out.append(f"| {r[0]} | {r[1]:.4g} | " + " | ".join(cells) + f" | {r[2+2*(len(Ds)-1)]:+.3e}, {r[3+2*(len(Ds)-1)]:.3f} |")
    return out


def selftest(mutate):
    nodes = [7.85e-5 * 2 ** i for i in range(7)] + [0.02, 0.05]
    th = np.linspace(0, np.pi, 40)
    s = 0.37
    Ds = [3.022, 3.024, 3.026, 3.028]
    ws = []
    for D in Ds:
        wp = {f: np.array([np.sin(0.3 * (np.log(x) + s * (D - 3.022) / 0.002 * 0.05) + (j + 1) * th) for x in nodes]) for j, f in enumerate(FIELDS)}
        ws.append(wp)
    rows = run(ws, Ds, nodes, lin=(mutate == "lin"))
    ds = np.array([[r[2 + 2 * a] for a in range(3)] for r in rows])
    want = s * 0.05
    ok = abs(np.median(ds) / want - 1) < 0.02
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}); planted delta {want:.4f}, got median {np.median(ds):.4f}")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    paths = [a for a in sys.argv[1:] if a.endswith(".npz")]
    ws, Ds, nodes = [], [], None
    for p in paths:
        zh, M, nd, D = load(p)
        assert nodes in (None, nd)
        nodes = nd
        ws.append(profiles(zh, M, nd)); Ds.append(D)
    assert Ds == sorted(Ds), "ascending D"
    rows = run(ws, Ds, nodes, lin=(mutate == "lin"))
    lines = ["# shift of the node profiles in ln x against D", "", "Per node, the least-squares shift delta (in ln x) of z(D_b) - z(D_a) = delta dw/dln x, "
             "and the share of |z(D_b) - z(D_a)|^2 it explains.", ""] + table(rows, Ds)
    print("\n".join(lines))
    if arg("--out"):
        open(arg("--out"), "w").write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
