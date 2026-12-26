"""y0est.py REPO_INNER_CONV CENTER.json J,M,N:V.npz[+V2.npz] ... [--kappa=5,6,16]
nk_second.py's Y0 of a block from saved weights v (column norms of A): the sum of W |F| over the exact residual, W = v on the
block's rows (kappa_b v for c), 1 and kappa_o or kappa_f outside.  Rows no V has take 2.  With the block's own v it must
reproduce the run's Y0."""
import json, sys, time
import numpy as np

sys.path.insert(0, sys.argv[1])
import nk_second as ns

args = [a for a in sys.argv[2:] if not a.startswith("--")]; kw = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
d = json.load(open(args[0])); ns.S = d["S"]; ns.RHO = tuple(d["rho"]); cen = ns.load_centre(args[0]); t0 = time.time()
kb, ko, kf = map(float, kw.get("kappa", "5,6,16").split(","))
e = cen.exact(); FY, Fc = ns.upper(e["FY"]), ns.upper(e["Fc"])
print(f"residual formed ({time.time() - t0:.0f} s)", flush=True)
for spec in args[1:]:
    blk, files = spec.split(":", 1); JB, MB, NB = map(int, blk.split(","))
    Vy, Vc = {}, {}
    for f in files.split("+"):
        z = np.load(f); nY = len(z["yj"]); v = z["v"]
        for j, m, x in zip(z["yj"], z["ym"], v[:nY]): Vy[int(j), int(m)] = max(Vy.get((int(j), int(m)), 0), float(x))
        for j, m, x in zip(z["cj"], z["cm"], v[nY:-1]): Vc[int(j), int(m)] = max(Vc.get((int(j), int(m)), 0), float(x))
    total = 0.0; line = []
    for name, F, V, lim, k in (("Y", FY, Vy, MB, 1.0), ("c", Fc, Vc, NB, kb)):
        h = ns.hw(F); rows = F.shape[0]
        j = np.arange(rows)[:, None]; m = np.arange(-h, h + 1)[None, :]; inside = (j <= JB) & (np.abs(m) <= lim)
        W = np.ones_like(F) if name == "Y" else np.where(j <= JB, ko, kf) * np.ones_like(F)
        parity = 1 if name == "Y" else 0
        for jj in range(min(rows, JB + 1)):
            for mm in range(-lim, lim + 1):
                if mm % 2 == parity and abs(mm) <= h: W[jj, h + mm] = k * V.get((jj, mm), 2.0)
        T = W * F; inner = float(T[inside].sum()); outer = float(T[~inside].sum()); total += inner + outer
        i = np.unravel_index(np.argmax(np.where(inside, T, 0)), T.shape)
        line.append(f"{name}: block {inner:.3e} (largest {T[i]:.2e} at j {i[0]}, mu {i[1] - h}, W {W[i]:.2e}, F {F[i]:.2e}), outside {outer:.3e}")
    print(f"block {blk}: Y0 {total:.4e}\n  " + "\n  ".join(line), flush=True)
