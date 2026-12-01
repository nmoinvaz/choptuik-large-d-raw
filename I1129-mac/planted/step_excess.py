"""#1129, the planted stepper's loss against the neutral-only model (reported, not judged).
A neutral error keeps its absolute size, so from t_0 its loss at t is rel(t_0) - rel(t) with rel = log10 |A_1(t)|/V
(a1_profile.py). Per field and grid point near s t_J, this prints the stepper's loss (a1_step.py's profile), the neutral
model's, and the excess. rel at t_0 = 0.05 t_J is a1_profile's grid point 0.05 (t_0 is 0.05 t_J rounded to 2^-40).
Usage: step_excess.py STEP.json PROF.json [--variant=212]"""
import sys
import json

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from band1_family import opt  # noqa: E402

st, pf = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
var = opt("variant", "212")
rows = st["outward"]["profile"][var]
grid = sorted(int(s) for s in pf["fields"]["U"]["rows"])
print(f"{sys.argv[1]} (variant {var}) against {sys.argv[2]}; D {st['D']:g}, N {st['N']}")
print("  s=t/t_J   field  loss   neutral  excess")
for r in rows:
    s = round(r["t_over_tJ"] * 100)
    if s not in grid or abs(r["t_over_tJ"] * 100 - s) > 0.6:
        continue
    for f, lf in r["per"].items():
        rel = pf["fields"][f]["rows"]
        neu = rel["5"]["rel"] - rel[str(s)]["rel"]
        ls = lf + var_bits * 0.30102999566398120 if (var_bits := int(var.rstrip("F"))) else lf
        print(f"  {r['t_over_tJ']:7.4f}  {f:5s} {ls:7.2f} {neu:7.2f} {ls - neu:7.2f}")
