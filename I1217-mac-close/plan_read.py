"""Norms of J x for the stored weak vectors on the stored and on the asked step plan (criteria.md), by double-double
products only.   python plan_read.py HP_REPO IN OUT.json --D=3.032 [--threads=2] [--mutate]
One D a run. x_1 and x_2 on the stored and the asked plan, x_1 on the halved one, the random vector on the stored one."""
import json, os, sys, time
a = [s for s in sys.argv[1:] if not s.startswith("--")]
repo, src, out = a
thr = next((int(s[10:]) for s in sys.argv if s.startswith("--threads=")), 2)
mutate = "--mutate" in sys.argv
only = float(next(s[4:] for s in sys.argv if s.startswith("--D=")))
sys.path.insert(0, os.path.join(repo, "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load
W = "I1153-mm5/out/weak/"
CASES = [(3.0220, "I1153-mm5/inputs/spectra/rn384_D3.0220_M384.npz", W + "rn_conv_D3.0220_M384_X.npz"),
         (3.0320, "I1153-macm3/m384/q384_D3.0320_M384.npz", W + "k_q384_D3.0320_M384_X.npz"),
         (3.0280, "I1153-mm5/inputs/spectra/rn384_D3.0280_M384.npz", W + "k_rn384_D3.0280_M384_X.npz")]
K7 = json.load(open(os.path.join(src, W + "k7_cross_M384.json")))["asked"]["stored_vectors"][0]
log = lambda m: print(time.strftime("%H:%M:%S", time.gmtime()), m, flush=True)

def halve(g):
    o = []
    for p, q in zip(g, g[1:]):
        o += [p, (p + q) / 2]
    return o + [g[-1]]

res, bad = {}, []
for D, state, xf in [c for c in CASES if c[0] == only]:
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(os.path.join(src, state)))
    assert float(meta["D"]) == D
    ch = pilot.Chart(zh, zl, meta, thr, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
    ch.replan(zh, zl, 1e-30, 0.05)
    s, n, M = ch.s, len(zh), int(meta["M"])
    X = np.load(os.path.join(src, xf))
    V, sig = X["X"][:, :2].copy(), X["sigma_exact"][:2]
    if mutate:
        V = np.random.default_rng(3).standard_normal(V.shape)
        V /= np.linalg.norm(V, axis=0)
    rnd = np.random.default_rng(5).standard_normal(n)
    rnd /= np.linalg.norm(rnd)
    asked = [list(g) for g in s.plan(zh, zl, 1e-30, 0.05)]
    plans = [("stored", [list(g) for g in ch.segs], 2), ("asked", asked, 2), ("halved", [halve(g) for g in asked], 1)]
    nodes = [float(x) for x in meta["nodes"]]
    d = dict(state=state, vectors=xf, sigma_stored_run=[float(v) for v in sig], nodes=nodes)
    for name, segs, m in plans[:1] if mutate else plans:
        t = time.time()
        s.set_segs(segs)
        out_ = []
        for v in [V[:, j] for j in range(m)] + ([rnd] if name == "stored" else []):
            r = s.jvp(zh, zl, np.ascontiguousarray(v), np.zeros(n))
            out_.append(np.asarray(r[0]) + np.asarray(r[1]))
        e = out_[0] ** 2
        blocks = [float(e[4 * M * i:4 * M * (i + 1)].sum() / e.sum()) for i in range(len(nodes) + 1)]
        d[name] = dict(steps=sum(len(g) - 1 for g in segs), steps_tilted=len(segs[nodes.index(0.01)]) - 1,
                       Jx=[float(np.linalg.norm(u)) for u in out_[:m]], blocks_x1=blocks)
        if name == "stored":
            d["random"] = float(np.linalg.norm(out_[-1]))
        log(f"D {D} {name}: {d[name]['steps']} steps ({d[name]['steps_tilted']} tilted), |J x_j| "
            + " ".join(f"{v:.4e}" for v in d[name]["Jx"]) + f", random {d['random']:.2f}, block 7 share {blocks[7]:.4f}, {time.time() - t:.0f} s")
        if d["random"] < 100 * d[name]["Jx"][0]:
            bad.append(f"D {D} {name}: random vector not large")
    rep = max(abs(x / y - 1) for x, y in zip(d["stored"]["Jx"], sig))
    if rep > 1e-3:
        bad.append(f"D {D}: the stored plan misses the stored values by {rep:.1e}")
    if not mutate:
        d["r"], d["b"] = d["asked"]["Jx"][0] / d["stored"]["Jx"][0], d["halved"]["Jx"][0] / d["asked"]["Jx"][0] - 1
        d["w7"] = d["asked"]["blocks_x1"][7]
        d["R1"] = "the plan's" if d["r"] >= 10 and abs(d["b"]) <= 0.01 else "not the plan's" if abs(d["r"] - 1) <= 0.1 else "undecided"
        if D == 3.0220 and abs(d["asked"]["Jx"][0] / K7 - 1) > 1e-3:
            bad.append(f"D {D}: the asked plan misses k7_cross's {K7:.4e}")
        log(f"D {D}: r {d['r']:.3g}, b {d['b']:.1e}, w7 {d['w7']:.4f}, reproduces to {rep:.1e}: {d['R1']}")
    res[str(D)] = d
    json.dump(dict(cases=res, failures=bad), open(out, "w"), indent=1)
log("controls: " + ("; ".join(bad) if bad else "ok"))
sys.exit(1 if bad else 0)
