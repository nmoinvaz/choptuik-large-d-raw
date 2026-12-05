"""#1177 below D 216: grade one solve against the bars of I1177-win2/step3/plan_below216.md section 5, as written before its run.
python grade_below216.py RAWFOLDER D GRID_CSV PRED_GUESS_DIST [--mutate=delta|F|guess|err] [--dir=NAME] [--dmut=1e-16]
RAWFOLDER holds D<D>/ with record.jsonl, run.log, kstar/, jump/ (a point of run_point_deg.sh, records made by make_records_win2.sh).
Prints each bar; exit 0 when B1, B2, B3 and G hold. B1 |direct - C| <= E from GRID_CSV (the fit's value and E at D, plan_below216/grid146.csv);
also reports the share of E, the difference against E + err_sum, and c19, c21, c23 from kmax_rule.py."""
import csv
import json
import re
import subprocess
import sys

from mpmath import mp, mpf

mp.dps = 60
raw, D, grid, pred = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
mut = next((a.split("=")[1] for a in sys.argv[5:] if a.startswith("--mutate=")), "")
dirname = next((a.split("=")[1] for a in sys.argv[5:] if a.startswith("--dir=")), f"D{D}")      # the run's folder under RAWFOLDER (default D<D>)
P = f"{raw}/{dirname}"
row = next((r for r in csv.DictReader(open(grid)) if r["D_str"] == D), None)      # no row at D 100 (the fit is not a method there): B1 is then not graded
C, E = (mpf(row["Delta_pred"]), float(row["E"])) if row else (None, None)
rec = [json.loads(x) for x in open(f"{P}/record.jsonl") if x.strip()][-1]
dmut = next((a.split("=")[1] for a in sys.argv[5:] if a.startswith("--dmut=")), "1e-16")      # the Delta control's size (1e-16 for the walk; 1e-14 where E is 2e-15, as at D 150)
Dl = mpf(rec["Delta"]) + (mpf(dmut) if mut == "delta" else 0)
F = float(rec.get("F_final") or rec.get("F_solve")) * (1e20 if mut == "F" else 1)
es, xm = float(rec["err_sum"]), float(rec.get("err_xcheck_M") or 0)
es = es * (1e3 if mut == "err" else 1)      # the control of B3: err_sum x 1e3 must fail it
d = Dl - C if C is not None else None
bad = []


def ok(name, good, text):
    print(("ok   " if good else "FAIL ") + f"{name}: {text}")
    if not good:
        bad.append(name)


if d is None:
    print("skip B1: no grid row at this D (not graded)")
else:
    ok("B1", abs(float(d)) <= E, f"|direct - C| {abs(float(d)):.3e} vs E {E:.4e} = {abs(float(d)) / E:.4f} E (against E + err_sum {abs(float(d)) / (E + es):.4f}); direct - C = {mp.nstr(d, 5)}")
ok("B2a", F <= 1e-48, f"F_final {F:.3e} (od)")
kj = open(f"{P}/run.log", encoding="utf-8").read()
ok("B2b", bool(re.search(r"kstar rc 0", kj)), "kstar rc 0" if re.search(r"kstar rc 0", kj) else "kstar rc not 0")
gl = open(f"{P}/jump/ks_gate.log", encoding="utf-8").read().strip().splitlines()
ch = [float(m.group(1)) for m in (re.search(r"residual change ([0-9.e+\-]+)", l) for l in gl) if m]
ok("B2c", bool(ch) and ch[-1] <= 1e-64, f"gate's last change {ch[-1] if ch else None}")
ok("B2d", xm / es >= 0.5, f"err_xcheck_M {xm:.3e} / err_sum {es:.3e} = {xm / es:.3f} (bar >= 0.5)")
ok("B3", es <= 1e-19, f"err_sum {es:.3e} vs 1e-19")
jl = open(f"{P}/jump/jump.log", encoding="utf-8").read()
st = re.search(r"start: max \|F\| ([0-9.e+\-]+), Delta ([0-9.]+)", jl)
cv = re.search(r"^  converged; Delta ([0-9.]+)", jl, re.M)
gd = float(mpf(st.group(2)) - mpf(cv.group(1))) * (1e3 if mut == "guess" else 1)
its = len(re.findall(r"^  it \d+: \|F\|", jl, re.M))
ok("G", cv is not None and abs(gd) <= 10 * abs(pred), f"guess distance {gd:+.4e} = {abs(gd) / abs(pred):.2f} x the predicted {pred:.3e}, limit {10 * abs(pred):.3e}; jump converged in {its} iterations, start |F| {st.group(1)}")
try:
    k = subprocess.run([sys.executable, r"C:/Users/nathan/Source/i1177-run/tools_deg/kmax_rule.py", f"{P}/tail/release_ls.jsonl"], capture_output=True, text=True).stdout.strip().splitlines()
    print("info kmax_rule:", k[-1][:220] if k else "(no output)")
except Exception as e:  # noqa: BLE001
    print("info kmax_rule:", e)
print("failed:", ", ".join(bad) if bad else "none")
sys.exit(1 if bad else 0)
