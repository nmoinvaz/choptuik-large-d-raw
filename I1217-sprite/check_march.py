"""P-node, P-trans, P-chart of REPORT.md E0 on stored states. Usage: check_march.py STATE_REL NP SEGS [--mutate=...] [--chart=A,kappa]"""
import sys, time, json
import numpy as np
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L, march as Mr

RAW = "/home/sprite/raw1217/"
rel, Np = sys.argv[1], int(sys.argv[2])
segs = [int(s) for s in sys.argv[3].split(",")]
mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
chart = next((a.split("=")[1] for a in sys.argv if a.startswith("--chart=")), "")
S = L.load(RAW + rel)
M, N = S["M"], 2 * S["M"]
meta = S["meta"]
A, kappa = (float(x) for x in chart.split(",")) if chart else (meta["A"], meta["kappa"])
rec = []
for b in segs:
    xa, xb = S["nodes"][b], S["nodes"][b + 1]
    valley = (xa, xb) == (0.01, 0.02)
    f0 = np.array(L.node(S, b)); f1 = np.array(L.node(S, b + 1))
    if valley:
        h, hp_ = Mr.tilt_profile(M, xa, f0[3], A, kappa, meta["iv"])
        h, hp_ = Mr.trunc(h, Np), Mr.trunc(hp_, Np)
    else:
        h = hp_ = None
    seg = Mr.Segment(S["omega"], S["n"], xa, xb, Np, h, hp_, mutate)
    bg0 = Mr.trunc(f0, Np)
    # translation tangent: d_theta of the node's fields
    k = np.fft.rfftfreq(Np, d=1.0 / Np); k[-1] = 0
    dth = lambda f: np.fft.irfft(1j * k * np.fft.rfft(f, axis=-1), n=Np, axis=-1)
    V0 = dth(bg0)[None]
    t0 = time.time()
    bg1, V1, info = seg.run(bg0, V0)
    want = Mr.trunc(f1, Np)
    rel_end = [float(np.abs(g - w).max() / np.abs(w).max()) for g, w in zip(bg1, want)]
    wantV = dth(want)
    rel_tr = float(np.abs(V1[0] - wantV).max() / np.abs(wantV).max())
    rec.append(dict(seg=b, x=[xa, xb], valley=valley, Np=Np, A=A, kappa=kappa, mutate=mutate, node_rel=rel_end, trans_rel=rel_tr,
                    wall=round(time.time() - t0, 1), **info))
    np.savez(f"cm_{rel.split('/')[-1][:-4]}_N{Np}_s{b}{'_'+mutate if mutate else ''}{'_A'+chart if chart else ''}.npz", bg1=bg1, V1=V1)
    print(json.dumps(rec[-1]), flush=True)
json.dump(rec, open(f"check_march_{rel.split('/')[-1][:-4]}_N{Np}_{'_'.join(map(str,segs))}{'_' + mutate if mutate else ''}"
                    f"{'_A' + chart if chart else ''}.json", "w"), indent=1)
