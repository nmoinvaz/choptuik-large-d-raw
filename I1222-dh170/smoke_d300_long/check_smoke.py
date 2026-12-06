import json, sys, numpy as np
S = sys.argv[1]
def jl(p): return [json.loads(x) for x in open(p)]
ref = {r["event"]: r for r in jl(f"{S}/../smoke_d300/nk2_new/nk.jsonl") if r["event"] in ("solve",)}
refrec = jl(f"{S}/../smoke_d300/nk2_new/release_ls.jsonl")[0]
ok = True
def chk(name, c, msg=""):
    global ok; ok &= bool(c); print("PASS" if c else "FAIL", name, msg)
# default path equals the stored nk2_new
d = jl(f"{S}/lg_default/nk.jsonl"); dsolve = [r for r in d if r["event"] == "solve"][0]
chk("default dDelta = nk2_new's", dsolve["dDelta"] == ref["solve"]["dDelta"], f"{dsolve['dDelta']!r} {ref['solve']['dDelta']!r}")
chk("default products = 2", dsolve["products"] == 2 and not any(r["event"] == "product" for r in d))
a = np.load(f"{S}/lg_default/release_ls_h25-27_D300.0000.npz"); b = np.load(f"{S}/nk2_new_release_ls_h25-27_D300.0000.npz")
chk("default saved state = nk2_new's", all(np.array_equal(a[k], b[k]) for k in a.files if k != "meta"), str(a.files))
# long
l = jl(f"{S}/lg_long/nk.jsonl"); lp = [r for r in l if r["event"] == "product"]; lsolve = [r for r in l if r["event"] == "solve"][0]
lrec = jl(f"{S}/lg_long/release_ls.jsonl")[0]
chk("long: product 2 dDelta = nk2_new's solve", lp[1]["dDelta"] == ref["solve"]["dDelta"], f"{lp[1]['dDelta']!r}")
chk("long: last product = dDelta_full", lp[-1]["dDelta"] == lrec["dDelta_full"], f"{lp[-1]['dDelta']!r} {lrec['dDelta_full']!r}")
chk("long: 12 products logged, j = 1..12", [r["j"] for r in lp] == list(range(1, 13)), str([r["j"] for r in lp]))
chk("long: solve record unconverged, no refresh", lsolve["products"] == 12 and not lsolve["refreshed"] and not lsolve["converged"], str({k: lsolve[k] for k in ("products", "refreshed", "converged")}))
chk("long: only one pc formed", sum(r["event"] == "pc_formed" for r in l) == 1)
sys.path.insert(0, "..")
import check_1222b
st = check_1222b.settle([r["dDelta"] for r in lp])
chk("long: settle() finds the D 300 plateau at product 6, value = nk2_new's", st is not None and st[0] == 6 and st[1] == ref["solve"]["dDelta"], str(st))
chk("long: the iterate then leaves the plateau by more than 1e-29 (blow-up past the floor)", max(abs(r["dDelta"] - st[1]) for r in lp[6:]) > 1e-29)
chk("long: the step is logged, not taken", lrec.get("long") is True and lrec.get("step_taken") is False and "trials" not in lrec)
print("long dDelta by product:", [f"{r['dDelta']:.6e}" for r in lp])
print("long res by product:", [f"{r['res']:.2e}" for r in lp])
# ctl: usual step_tol
c = jl(f"{S}/lg_ctl/nk.jsonl"); cp = [r for r in c if r["event"] == "product"]; csolve = [r for r in c if r["event"] == "solve"][0]
chk("ctl: --nk_step_tol 1e-12 stops at 2 products", len(cp) == 2 and csolve["converged"] and csolve["products"] == 2, f"{len(cp)} {csolve['converged']}")
chk("ctl: its 2 products equal the long run's first 2", [(r["dDelta"], r["res"], r["change"]) for r in cp] == [(r["dDelta"], r["res"], r["change"]) for r in lp[:2]])
sys.exit(0 if ok else 1)
