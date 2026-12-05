"""E4 tangent chain, resumable and column-split. Usage:
chain2.py STATE_REL OUT_PREFIX [--d=low|wide] [--group=g/ng] [--common=0] [--Np=640] [--chart=A,kappa] [--last=19] [--Kc=40] [--resume=1]
Columns: the centre-unknown basis of lib1217.basis_vectors (low: p1 odd k<=5, c0 even k<=4; wide: p1 odd k<=23, c0 even k<=24), unit-norm,
split by index mod ng (group g) plus the common column. B0 by complex step through the centre series (K = Kc); segments by march.Segment with the
state's own chart (or --chart). After every segment OUT_PREFIX.partial.npz/.json are rewritten, so a restart with --resume=1 continues."""
import sys, time, json, os
import numpy as np
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L, march as Mr

RAW = "/home/sprite/raw1217/"
rel, outp = sys.argv[1], sys.argv[2]
opt = lambda n, d: next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{n}=")), d)
Np = int(opt("Np", "640")); dsel = opt("d", "low"); chart = opt("chart", ""); lastseg = int(opt("last", "19")); Kc = int(opt("Kc", "40"))
g, ng = (int(x) for x in opt("group", "0/1").split("/")); common = int(opt("common", "0")); resume = opt("resume", "0") == "1"
S = L.load(RAW + rel)
M, N, meta = S["M"], 2 * S["M"], S["meta"]
A, kappa = (float(x) for x in chart.split(",")) if chart else (meta["A"], meta["kappa"])
kp, kc_ = (5, 4) if dsel == "low" else (23, 24)
Vall, labels_all = L.basis_vectors(M, kp, kc_)
Vall = Vall / np.linalg.norm(Vall, axis=0)
idx = [i for i in range(Vall.shape[1]) if i % ng == g]
if common not in idx:
    idx = [common] + idx
V = Vall[:, idx]; labels = [labels_all[i] for i in idx]
d = V.shape[1]
print(f"{rel}: M {M} D {S['D']} d {d}/{Vall.shape[1]} group {g}/{ng} Np {Np} A {A} kappa {kappa} last {lastseg}", flush=True)
eps = 1e-30
p1c = L.odd(S["p1"])[None, :] + 1j * eps * L.odd(V[:M].T)
c0c = L.even(S["c0"])[None, :] + 1j * eps * L.even(V[M:].T)
t0 = time.time()
P, Mm, Aa, C = L.centre_series(p1c, c0c, S["omega"], S["n"], Kc)
x0 = S["nodes"][0]
v0 = np.array([sum(F[k] * x0 ** k for k in range(Kc + 1)).imag / eps for F in (P, Mm, Aa, C)]).transpose(1, 0, 2)
print(f"B0 done ({time.time() - t0:.1f} s)", flush=True)
w = np.sqrt(M / Np)
V0 = Mr.trunc(v0, Np)
G = {0: V0.copy()}
rec = dict(state=rel, D=S["D"], M=M, d=d, Np=Np, A=A, kappa=kappa, Kc=Kc, colidx=idx, labels=[list(l) for l in labels], seg=[])
b0 = 0
pf = outp + ".partial"
if resume and os.path.exists(pf + ".npz"):
    Z = np.load(pf + ".npz"); rec = json.load(open(pf + ".json"))
    assert rec["colidx"] == idx and rec["Np"] == Np and abs(rec["A"] - A) < 1e-15
    G = {int(k[1:]): Z[k] for k in Z.files if k.startswith("G")}
    b0 = len(rec["seg"]); V0 = G[b0]
    print(f"resumed after segment {b0 - 1}", flush=True)
for b in range(b0, lastseg + 1):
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
    nrel = max(float(np.abs(a - c).max() / np.abs(c).max()) for a, c in zip(bg1, want))
    V0 = V1; G[b + 1] = V1.copy()
    sv = np.linalg.svd((w * V1.reshape(d, -1)).T, compute_uv=False)
    rec["seg"].append(dict(seg=b, x=[xa, xb], valley=valley, node_rel=nrel, steps=info["steps"], fev=info["fev"], wall=round(time.time() - t0, 1),
                           sv_min=float(sv[-1]), sv_max=float(sv[0]), finite=info["finite"]))
    print(json.dumps(rec["seg"][-1]), flush=True)
    np.savez(pf + ".npz", **{f"G{k}": v for k, v in G.items()}, V=V)
    json.dump(rec, open(pf + ".json", "w"))
    if not info["finite"]:
        break
np.savez(outp + ".npz", **{f"G{k}": v for k, v in G.items()}, V=V)
json.dump(rec, open(outp + ".json", "w"), indent=1)
print("done", flush=True)
