"""E4: the centre-regular tangent family through the nodes. Usage: chain.py STATE_REL OUT_PREFIX [--d=low|wide] [--Np=640] [--chart=A,kappa] [--nodes=0..20]
B0 by complex step through the centre series (K = 40); segments by march.Segment with the state's own chart (or --chart)."""
import sys, time, json
import numpy as np
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L, march as Mr

RAW = "/home/sprite/raw1217/"
rel, outp = sys.argv[1], sys.argv[2]
opt = lambda n, d: next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{n}=")), d)
Np = int(opt("Np", "640")); dsel = opt("d", "low"); chart = opt("chart", ""); lastseg = int(opt("last", "19")); Kc = int(opt("Kc", "40"))
S = L.load(RAW + rel)
M, N, meta = S["M"], 2 * S["M"], S["meta"]
A, kappa = (float(x) for x in chart.split(",")) if chart else (meta["A"], meta["kappa"])
kp, kc_ = (5, 4) if dsel == "low" else (23, 24)
V, labels = L.basis_vectors(M, kp, kc_)
V = V / np.linalg.norm(V, axis=0)
d = V.shape[1]
print(f"{rel}: M {M} D {S['D']} d {d} Np {Np} A {A} kappa {kappa}", flush=True)
# B0 by complex step
eps = 1e-30
p1c = L.odd(S["p1"])[None, :] + 1j * eps * L.odd(V[:M].T)
c0c = L.even(S["c0"])[None, :] + 1j * eps * L.even(V[M:].T)
t0 = time.time()
P, Mm, Aa, C = L.centre_series(p1c, c0c, S["omega"], S["n"], Kc)
x0 = S["nodes"][0]
v0 = np.array([sum(F[k] * x0 ** k for k in range(Kc + 1)).imag / eps for F in (P, Mm, Aa, C)]).transpose(1, 0, 2)  # (d, 4, N)
print(f"B0 done ({time.time() - t0:.1f} s); |B0 v| max {np.abs(v0).max():.3e}", flush=True)
w = np.sqrt(M / Np)
def norms(T):
    return w * np.sqrt((T ** 2).sum(axis=(1, 2)))
V0 = Mr.trunc(v0, Np)
G = {0: V0.copy()}
rec = dict(state=rel, D=S["D"], M=M, d=d, Np=Np, A=A, kappa=kappa, Kc=Kc, labels=[list(l) for l in labels], seg=[])
for b in range(0, lastseg + 1):
    xa, xb = S["nodes"][b], S["nodes"][b + 1]
    f0 = np.array(L.node(S, b)); f1 = np.array(L.node(S, b + 1))
    valley = (xa, xb) == (0.01, 0.02)
    if valley:
        h, hp_ = Mr.tilt_profile(M, xa, f0[3], A, kappa, meta["iv"]); h, hp_ = Mr.trunc(h, Np), Mr.trunc(hp_, Np)
    else:
        h = hp_ = None
    seg = Mr.Segment(S["omega"], S["n"], xa, xb, Np, h, hp_)
    t0 = time.time()
    bg1, V1, info = seg.run(Mr.trunc(f0, Np), V0)
    want = Mr.trunc(f1, Np)
    nrel = max(float(np.abs(g - ww).max() / np.abs(ww).max()) for g, ww in zip(bg1, want))
    V0 = V1
    G[b + 1] = V1.copy()
    sv = np.linalg.svd((w * V1.reshape(d, -1)).T, compute_uv=False)
    rec["seg"].append(dict(seg=b, x=[xa, xb], valley=valley, node_rel=nrel, steps=info["steps"], fev=info["fev"], margin=info["margin"],
                           wall=round(time.time() - t0, 1), sv_min=float(sv[-1]), sv_max=float(sv[0]), colnorm_min=float(norms(V1).min()),
                           colnorm_max=float(norms(V1).max()), finite=info["finite"]))
    print(json.dumps(rec["seg"][-1]), flush=True)
    if not info["finite"]:
        break
np.savez(outp + ".npz", **{f"G{b}": g for b, g in G.items()}, V=V)
json.dump(rec, open(outp + ".json", "w"), indent=1)
