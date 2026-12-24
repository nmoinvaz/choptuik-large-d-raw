"""scan_r.py J [H]: for row J of the default M = 5 design on the ray in cov/s2, the Lam of the disc certificate at each
of the row's centres for a list of radii r (n by row radius); writes scan/row_JJ.json. Not a covering: it only sizes r."""
import sys, os, json, time
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import lemma6b1_cover_M as C
import lemma6b1_cover_M5_discs as W
W.set_discs(open('/home/nathan/Source/out-360s5/discs_table.txt').read().strip())
from flint import acb, arb, ctx
import lemma6b1_disc_M as LDM
import lemma6_usys_M as UM
import validated_int as VI
import lemma6b1_cover as LC
J = int(sys.argv[1])
M = 5
RS = [rw_r for rw_r in (24, 16, 12, 10, 8, 6, 5, 4, 3, 2)]
runs = "/home/nathan/Source/out-360s5/cov/s3"
out = f"/home/nathan/Source/out-360s5/scan/first3_{J:02d}.json"
rows = C.design(M)
rw = rows[J]
ray = json.load(open(os.path.join(runs, "ray.json")))
assert ray["rho"] == [x["rho"] for x in rows]
ctx.prec = VI.PREC
lo = C.lohner_restore(M, ray["sets"][str(J)])
leg = UM.UArc(str(rw["rho"]))
nd = UM.SysUM(M).nd
n = 70 if rw["rho"] >= 100 else 60 if rw["rho"] >= 50 else 50
res = {"j": J, "rho": rw["rho"], "r_design": rw["r"], "n": n, "discs": []}
hstep = 1e-3
t00 = time.time()
for k, tk in enumerate(rw["t"][:1]):
    if k > 0:
        ns, hstep = LC.run_to(lo, leg, rw["t"][k - 1], tk, hstep)
    X = lo.box()
    ctx.prec = C.DISC_PREC
    c = leg.xi(acb(arb(tk)))
    lam = {}
    passed = 0
    for r in RS:
        if r > rw["r"] or r < rw["r"] / 2:
            continue
        o = LDM.certify(M, c, X[:nd], X[nd], str(r), n)
        lam[r] = float(o["Lam"].upper())
        if o["ok"]:
            passed += 1
            if passed >= 2:
                break
    ctx.prec = VI.PREC
    res["discs"].append({"k": k, "t": tk, "box_rad": C.maxrad(X, nd), "lam": lam})
    print(f"row {J} rho {rw['rho']} disc {k}/{rw['K']}: " + " ".join(f"r{r} {v:.3g}" for r, v in lam.items())
          + f" [{time.time() - t00:.0f} s]", flush=True)
json.dump(res, open(out, "w"), indent=1)
