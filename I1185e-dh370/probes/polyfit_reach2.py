"""how many rows extrapolate_fits touches: those past the comparison chains' frontier, and those whose err it sets"""
import importlib.util, os, sys
tree, raw = sys.argv[1], sys.argv[2]
hp = os.path.join(tree, "hp"); os.chdir(hp); sys.path.insert(0, hp)
sys.argv = ["export_delta_all.py", raw]
spec = importlib.util.spec_from_file_location("export_delta_all", os.path.join(hp, "export_delta_all.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.RAW = os.path.abspath(raw)
ext = m.extrapolate_fits
def wrap(rows):
    n0 = sum("fits extrapolated" in (r.get("_terms") or {}) for r in rows)
    basis = [r for r in rows if r["kind"] == "chain_fit" and r["err_kind"].startswith("fits") and not r["err_kind"].endswith("one-sided")]
    fr = [r for r in rows if r["kind"] == "chain_fit" and r["err_kind"].startswith("fits")]
    print("chain_fit rows with a fits term", len(fr), "basis", len(basis), "EXTRAP_N", m.EXTRAP_N, "frontier D", fr[-1]["D"] if fr else None)
    ext(rows)
    n1 = [r for r in rows if "fits extrapolated" in (r.get("_terms") or {})]
    print("rows given a 'fits extrapolated' term", len(n1) - n0, "rows whose err it set", sum(r["err_kind"] == "fits extrapolated" for r in rows))
    print("chain_fit rows past the frontier:", sum(r["kind"] == "chain_fit" and float(r["D"]) > float(fr[-1]["D"]) + m.TOL_D for r in rows) if fr else None)
m.extrapolate_fits = wrap
m.build()
