"""Band-edge content of a state's blocks: the harmonics k = 0 ... M of each field block's parity extension to 2M points (resample_z's transform).
    python band_tail.py STATE.npz [STATE.npz ...] [--frac 0.9375] [--json OUT.json]
    python band_tail.py --selftest [--mutate]
Per node i (block at 2M + 4M i; components odd, odd, even, even): P = largest amplitude over its 4 components, T = largest in k in [frac M, M],
R = T / P, alpha = -slope of ln(running max over 8 harmonics) against k over [M/2, frac M] (floor 1e-26 excluded). valley = nodes of the meta's valley segment."""
import json
import sys

import numpy as np

PAR = ["odd", "odd", "even", "even"]
FLOOR = 1e-26


def amps(v, odd):
    """|rfft| / 2M of the 2M-point sequence [v, v] (even blocks: f(theta + pi) = f, even k) or [v, -v] (odd blocks, odd k), as resample_z extends them (k = 0 ... M)"""
    full = np.r_[v, -v] if odd else np.r_[v, v]
    return np.abs(np.fft.rfft(full)) / len(full)


def block_stats(blk, M, frac):
    """blk: 4 x M. returns P, T, R, alpha, env_floor_hit"""
    A = np.array([amps(blk[c], PAR[c] == "odd") for c in range(4)])
    P = float(A.max())
    k0 = int(np.ceil(frac * M))
    T = float(A[:, k0:].max())
    env = np.array([A.max(axis=0)[max(0, k - 4):k + 5].max() for k in range(M + 1)])
    ks = np.arange(M // 2, k0)
    ok = env[ks] > FLOOR
    if ok.sum() < 20:
        return P, T, T / P, float("nan"), True
    al = -float(np.polyfit(ks[ok], np.log(env[ks][ok]), 1)[0])
    return P, T, T / P, al, bool((~ok).any())


def read(path, frac):
    a = np.load(path, allow_pickle=True)
    zh, zl, m = a["zh"], a["zl"], json.loads(str(a["meta"]))
    M, nodes = int(m["M"]), list(m["nodes"])
    z = np.asarray(zh) + np.asarray(zl)
    K = len(nodes)
    v0, v1 = (nodes.index(x) for x in m["valley"])
    rows = []
    for i in range(K):
        o = 2 * M + 4 * M * i
        P, T, R, al, hit = block_stats(z[o:o + 4 * M].reshape(4, M), M, frac)
        rows.append(dict(node=i, x=nodes[i], P=P, T=T, R=R, alpha=al, floor_hit=hit))
    pair = [rows[v0], rows[v1]]
    val = dict(P=max(r["P"] for r in pair), T=max(r["T"] for r in pair), alpha=min(r["alpha"] for r in pair))
    val["R"] = val["T"] / val["P"]
    return dict(file=path.split("/")[-1], D=float(m["D"]), M=M, Delta=float(zh[-1] + zl[-1]), valley_nodes=[v0, v1], valley=val, nodes=rows,
                worst_node=max(rows, key=lambda r: r["R"])["node"])


def selftest(mutate):
    M, al = 320, 0.05
    k = np.arange(M + 1)
    th = np.pi * np.arange(M) / M
    sg = np.random.default_rng(1).choice([-1.0, 1.0], M)
    fe = sum(sg[j] * np.exp(-al * j) * np.cos(j * th) for j in range(0, M, 2))   # f(theta + pi) = f: even harmonics only (blocks 'even')
    fo = sum(sg[j] * np.exp(-al * j) * np.sin(j * th) for j in range(1, M, 2))   # f(theta + pi) = -f: odd harmonics (blocks 'odd')
    blk = np.array([fo, fo, fe, fe])
    P, T, R, a, _ = block_stats(blk, M, 0.9375)
    want_a = al + (0.01 if mutate else 0.0)
    want_R = 0.5 * np.exp(-al * 0.9375 * M)   # a cosine pair splits its amplitude in two; the mean (k = 0) keeps all of it
    ok = abs(a - want_a) < 1e-3 * want_a and abs(np.log(R / want_R)) < 0.05
    print(f"planted alpha {want_a} R {want_R:.3e}: measured alpha {a:.5f} R {R:.3e} P {P:.3f}: {'ok' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    A = sys.argv[1:]
    if "--selftest" in A:
        sys.exit(selftest("--mutate" in A))
    frac = float(A[A.index("--frac") + 1]) if "--frac" in A else 0.9375
    out = A[A.index("--json") + 1] if "--json" in A else None
    files = [a for i, a in enumerate(A) if a.endswith(".npz")]
    res = [read(f, frac) for f in files]
    for r in res:
        v = r["valley"]
        print(f"{r['file']:34s} D {r['D']:<8g} M {r['M']} valley nodes {r['valley_nodes']}: P {v['P']:.3e} T {v['T']:.3e} R {v['R']:.3e} alpha {v['alpha']:.4f}; worst node {r['worst_node']}")
    if out:
        json.dump(res, open(out, "w"), indent=1)
