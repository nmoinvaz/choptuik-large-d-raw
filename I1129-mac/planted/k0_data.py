"""#1129: does K_0 at 1e-64 depend on the data's precision? (k0_cause.py: a 1e-16 change of the data moves a_k by
1e10.6 relative at order 60.) interior_mp.centre0 at --bits arithmetic on one state, its 8 parts summed exactly and
rounded to 106 bits, 212 bits, and not rounded (the full od sum, about 424 bits). Per data precision: K_0 by
interior_mp.py's rule at x 0.7, sqrt(1/2), sqrt(2/3) for tol 1e-32, 1e-48, 1e-64; per order, log10 of the relative
difference of the 106-bit and 212-bit sets from the full one (max over fields p, m, c, B).
Control, must hold or the run is void: the 106-bit row reproduces k0_basis.py's 326-bit counts at 1e-64 (144, 146, 173
at the three x) within 1, so the arithmetic precision does not enter. Exit 1 if it fails.
    k0_data.py STATE.npz [--K=300] [--bits=640] [--json=OUT.json]"""
import sys, json, math, time
import numpy as np
import mpmath as mp
import interior_mp as IM
import k0_basis as KB

opt = lambda n, d: next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{n}=")), d)  # noqa: E731
path = [x for x in sys.argv[1:] if not x.startswith("--")][0]
K, bits = int(opt("K", "300")), int(opt("bits", "640"))
XS = (0.7, math.sqrt(0.5), math.sqrt(2 / 3))
REF106 = (144, 146, 173)
mt, zfull, _ = IM.load(path, 106)
M = int(mt["M"])
D = mp.mpf(mt.get("D_str", mt["D"]))
F, out = {}, dict(state=path, K=K, bits=bits, rows={})
for tag, db in (("106", 106), ("212", 212), ("full", None)):
    with mp.workprec(db or 1200):
        z = [+v for v in zfull]
    t0 = time.time()
    F[tag] = IM.centre0(z[:M], z[M:2 * M], z[-1], D - 2, M, K, bits)
    ln = KB.norms(F[tag])
    row = {}
    for x in XS:
        val = KB.values(F[tag], x)
        row[f"{x:.4f}"] = {f"{tol:.0e}": KB.k0_rules(ln, val, x, K, KB.R_slope(ln, K), tol)[2] for tol in (1e-32, 1e-48, 1e-64)}
    out["rows"][tag] = dict(k0=row, sec=time.time() - t0, R_slope=KB.R_slope(ln, K), R_root=KB.R_root(ln, K))
    print(f"data {tag} bits ({time.time() - t0:.0f} s, R_c slope {KB.R_slope(ln, K):.4f}, root {KB.R_root(ln, K):.4f}): "
          + "; ".join(f"x {x}: " + ", ".join(f"{t} {k}" for t, k in r.items()) for x, r in row.items()), flush=True)
mp.mp.prec = bits
for tag in ("106", "212"):
    rel = []
    for k in range(K + 1):
        w = -999.0
        for f in KB.FIELDS:
            nr = max(abs(v) for v in F["full"][f][k])
            if nr == 0:
                continue
            d = max(abs(a - b) for a, b in zip(F[tag][f][k], F["full"][f][k]))
            if d:
                w = max(w, float(mp.log10(d / nr)))
        rel.append(w)
    out[f"log10_rel_{tag}"] = rel
    print(f"data {tag} against full, log10 relative difference at orders 10, 50, 100, 150, 175, 200, 250, {K}: "
          + ", ".join("%.1f" % rel[k] for k in (10, 50, 100, 150, 175, 200, 250, K)))
got = [out["rows"]["106"]["k0"][f"{x:.4f}"]["1e-64"] for x in XS]
ok = all(g is not None and abs(g - r) <= 1 for g, r in zip(got, REF106))
out["control"] = dict(got=got, ref=list(REF106), verdict="PASS" if ok else "FAIL")
print(f"control: 106-bit counts at 1e-64 {got} against k0_basis's {list(REF106)}: {'PASS' if ok else 'FAIL (run void)'}")
jo = opt("json", "")
if jo:
    json.dump(out, open(jo, "w"), indent=1)
sys.exit(0 if ok else 1)
