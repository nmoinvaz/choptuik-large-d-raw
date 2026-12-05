"""which rows of the export_delta_all table read extrapolate_fits' np.polyfit: build() in a fresh process for each variant:
as is, the fit's coefficients scaled by 1+1e-9 (far above its audited 4e-13), and extrapolate_fits a no-op;
usage: polyfit_reach.py TREE RAW VARIANT(base|pert|off) OUT.json ; polyfit_reach.py --diff A.json B.json"""
import importlib.util, os, sys, json, collections
if sys.argv[1] == "--diff":
    a, b = (json.load(open(p)) for p in sys.argv[2:4])
    out = collections.Counter(); ex = {}; rows = set()
    for k in a["rows"]:
        for c, v in a["rows"][k].items():
            if v != b["rows"][k].get(c):
                out[(a["rows"][k]["kind"], c)] += 1; rows.add(k); ex.setdefault((a["rows"][k]["kind"], c), (k, v, b["rows"][k].get(c)))
    print("rows differing", len(rows), "of", len(a["rows"]), "; fits table equal", a["fits"] == b["fits"], "; REPLACED", len(a["replaced"]), "rows, differing:", sum(x != y for x, y in zip(a["replaced"], b["replaced"])), [(x["D"], x["err"], x["err_kind"], "->", y["err"], y["err_kind"]) for x, y in zip(a["replaced"], b["replaced"]) if x != y][:3])
    for kc, v in sorted(out.items()): print("  ", kc, v, ex[kc])
    sys.exit(0)
tree, raw, variant, outp = sys.argv[1:5]
hp = os.path.join(tree, "hp"); os.chdir(hp); sys.path.insert(0, hp)
sys.argv = ["export_delta_all.py", raw]
spec = importlib.util.spec_from_file_location("export_delta_all", os.path.join(hp, "export_delta_all.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.RAW = os.path.abspath(raw)
np = m.np
if variant == "pert":
    pf = np.polyfit
    m.np.polyfit = lambda *a, **k: tuple(c * (1 + 1e-9) for c in pf(*a, **k))
elif variant == "off":
    m.extrapolate_fits = lambda rows: None
rows, fits = m.build()
json.dump(dict(replaced=[{c: str(v) for c, v in r.items()} for r in m.REPLACED], rows={repr(round(float(r["D"]), 9)): {c: str(v) for c, v in r.items()} for r in rows}, fits=[{c: str(v) for c, v in f.items()} for f in fits]), open(outp, "w"))
print(variant, len(rows), "rows")
