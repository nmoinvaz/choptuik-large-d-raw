"""Scan G_k(eps) for the chi(2) normal form on a log grid; brackets of the sign changes per k -> scan_normal.json"""
import sys, os, time, math, json
import multiprocessing as mp
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')

def work(args):
    import embedded_eps_n as E
    os.nice(10)
    m = E.Normal()
    out = []
    for e in args:
        g = E.collect(m, repr(e), KMAX, 160, tmax=45.0)
        out.append((e, [bool(x[0].mid() > 0) for x in g], [float(x[1]) for x in g[-1:]]))
    return out

KMAX = int(sys.argv[1]); procs = int(sys.argv[2]); dl = float(sys.argv[3]); emax = float(sys.argv[4]); emin = float(sys.argv[5])
if __name__ == "__main__":
    grid = []
    e = emax
    while e > emin:
        grid.append(e); e *= math.exp(-dl)
    chunks = [grid[i::procs * 6] for i in range(procs * 6)]
    t0 = time.time()
    with mp.get_context("spawn").Pool(procs) as pool:
        res = [r for part in pool.map(work, chunks) for r in part]
    res.sort(key=lambda r: -r[0])
    print("points", len(res), "seconds", round(time.time() - t0, 1))
    brs = {}
    for (e1, s1, _), (e2, s2, _) in zip(res, res[1:]):
        for k in range(min(len(s1), len(s2))):
            if s1[k] != s2[k]:
                brs.setdefault(k + 1, []).append((e2, e1))
    json.dump({"kmax": KMAX, "dl": dl, "brackets": {str(k): v for k, v in brs.items()}}, open("scan_normal.json", "w"))
    mins = {k: v[-1] for k, v in sorted(brs.items())}
    print("smallest-eps bracket per k (k: eps_mid, number of brackets):")
    print(", ".join(f"{k}:{0.5*(v[0]+v[1]):.5f}({len(brs[k])})" for k, v in list(mins.items())[:20]))
    print("... high k:", ", ".join(f"{k}:{0.5*(v[0]+v[1]):.5f}({len(brs[k])})" for k, v in list(mins.items())[-8:]))
    print("k with brackets:", len(brs), "max k", max(brs), "missing k in 2..max:", [k for k in range(2, max(brs)+1) if k not in brs][:20])
