"""Norms of J x for the stored weak vectors on the stored and on the asked step plan (criteria.md), by double-double
products only.   python plan_read_v2.py HP_REPO IN OUT.json --D=3.022 [--threads=2] [--mutate] [--dry [--mutate=block]]
One D a run. x_1 and x_2 on the stored and the asked plan, x_1 on the halved one, the random vector on the stored one.
v2 (plan_read.py died after its products where the node 0.01 is deleted): the tilted segment is the chart's own, all
indices are formed before the first product, and every product is logged and saved when it ends. Residual block b is the
step from node b - 1 to node b (0 the centre series, K the horizon series).
--dry: no product; J x is a stand-in that sits in the rows of the state's tilted segment, found from its meta alone, and
the share read there must be 1. --mutate=block reads block 7 whatever the nodes and must exit 1 where 0.01 is deleted."""
import json, os, sys, time
a = [s for s in sys.argv[1:] if not s.startswith("--")]
repo, src, out = a
thr = next((int(s[10:]) for s in sys.argv if s.startswith("--threads=")), 2)
mutate, dry, mblock = "--mutate" in sys.argv, "--dry" in sys.argv, "--mutate=block" in sys.argv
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

bad = []
D, state, xf = next(c for c in CASES if c[0] == only)
zh, zl, meta, segs_t, iv = pilot.start_state(*load(os.path.join(src, state)))
assert float(meta["D"]) == D
ch = pilot.Chart(zh, zl, meta, thr, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
ch.replan(zh, zl, 1e-30, 0.05)
s, n, M = ch.s, len(zh), int(meta["M"])
nodes = [float(x) for x in meta["nodes"]]
K = len(nodes)
lo, hi = (float(x) for x in meta.get("valley", (0.01, 0.02)))
b = nodes.index(lo) + 1
if nodes[b] != hi or ch.b != b - 1 or n != 4 * M * (K + 1) + 1:
    raise SystemExit(f"D {D}: the tilted segment {lo}-{hi} is not the chart's, or the layout is not K + 1 blocks of 4M")
X = np.load(os.path.join(src, xf))
V, sig = X["X"][:, :2].copy(), X["sigma_exact"][:2]
if V.shape != (n, 2):
    raise SystemExit(f"D {D}: vectors of shape {V.shape} for {n} unknowns")
if mutate:
    V = np.random.default_rng(3).standard_normal(V.shape)
    V /= np.linalg.norm(V, axis=0)
rnd = np.random.default_rng(5).standard_normal(n)
rnd /= np.linalg.norm(rnd)
asked = [list(g) for g in s.plan(zh, zl, 1e-30, 0.05)]
plans = [("stored", [list(g) for g in ch.segs], 2), ("asked", asked, 2), ("halved", [halve(g) for g in asked], 1)]
if any(len(p[1]) != K - 1 for p in plans):
    raise SystemExit(f"D {D}: a plan without K - 1 segments")
d = dict(state=state, vectors=xf, sigma_stored_run=[float(v) for v in sig], nodes=nodes, tilted=[lo, hi], tilted_block=b)
save = lambda: json.dump(dict(cases={str(D): d}, failures=bad), open(out, "w"), indent=1)
log(f"D {D}: {K} nodes, tilted segment {lo:g} to {hi:g}, residual block {b}; steps " + ", ".join(
    f"{name} {sum(len(g) - 1 for g in p)} ({len(p[b - 1]) - 1} tilted)" for name, p, _ in plans))

def product(v):
    if dry:
        r = np.zeros(n)
        r[4 * M * b:4 * M * (b + 1)] = 1e-9
        return r
    r = s.jvp(zh, zl, np.ascontiguousarray(v), np.zeros(n))
    return np.asarray(r[0]) + np.asarray(r[1])

rb = 7 if mblock else b
for name, segs, m in plans[:1] if mutate else plans:
    s.set_segs(segs)
    d[name] = dict(steps=sum(len(g) - 1 for g in segs), steps_tilted=len(segs[b - 1]) - 1, Jx=[])
    for lab, v in [(f"x_{j + 1}", V[:, j]) for j in range(m)] + ([("random", rnd)] if name == "stored" else []):
        t = time.time()
        r = product(v)
        nr = float(np.linalg.norm(r))
        if lab == "random":
            d["random"] = nr
        else:
            d[name]["Jx"].append(nr)
        if lab == "x_1":
            e = r[:-1] ** 2
            d[name]["blocks_x1"] = [float(e[4 * M * i:4 * M * (i + 1)].sum() / (e.sum() + r[-1] ** 2)) for i in range(K + 1)]
        log(f"D {D} {name} {lab}: |J x| {nr:.4e}" + (f", share in the tilted segment {d[name]['blocks_x1'][rb]:.4f}" if lab == "x_1" else "") + f", {time.time() - t:.0f} s")
        save()
if dry:
    ok = all(abs(d[p[0]]["blocks_x1"][rb] - 1) < 1e-12 for p in plans)
    log("dry: " + ("ok" if ok else f"FAIL, block {rb} is not the tilted segment"))
    sys.exit(0 if ok else 1)
for name in [p[0] for p in plans if p[0] in d]:
    if d["random"] < 100 * d[name]["Jx"][0]:
        bad.append(f"D {D} {name}: random vector not large")
rep = max(abs(x / y - 1) for x, y in zip(d["stored"]["Jx"], sig))
if rep > 1e-3:
    bad.append(f"D {D}: the stored plan misses the stored values by {rep:.1e}")
if not mutate:
    d["r"], d["b"] = d["asked"]["Jx"][0] / d["stored"]["Jx"][0], d["halved"]["Jx"][0] / d["asked"]["Jx"][0] - 1
    d["w_tilted"] = d["asked"]["blocks_x1"][b]
    d["R1"] = "the plan's" if d["r"] >= 10 and abs(d["b"]) <= 0.01 else "not the plan's" if abs(d["r"] - 1) <= 0.1 else "undecided"
    if D == 3.0220 and abs(d["asked"]["Jx"][0] / K7 - 1) > 1e-3:
        bad.append(f"D {D}: the asked plan misses k7_cross's {K7:.4e}")
    log(f"D {D}: r {d['r']:.4g}, b {d['b']:.1e}, share in the tilted segment {d['w_tilted']:.4f}, reproduces to {rep:.1e}: {d['R1']}")
save()
log("controls: " + ("; ".join(bad) if bad else "ok"))
sys.exit(1 if bad else 0)
