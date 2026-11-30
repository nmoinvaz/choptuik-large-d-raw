"""#1129: the gap between hp's H (ks_band.py) and ampl's band carried to x_l, and the cost of a direct ampl series at
other D (an estimate). Reads infer2_<tag>.json, band1_<tag>_zJ0.5.json, runs_i.txt. No verdict; exit 0.
Gap: log10 H - (log10 B_1(1/2) + log10 w(z_l)^N), w = (1 - z)/z, the scaling inference (i) checks between z 1/2 and 2/3.
Cost: t = t_1 (K / K_1)^p, p from the D 1e3 a = 4 K 700 and D 2000 a = 8 K 1300 runs at 326 bits (wall times beside
other jobs), K = 1.3 N."""
import json
import math
from datetime import datetime

for tag, btag in (("D1000", "D1000_ladder_a4"), ("D2000_a8", "D2000_a8")):
    i, b = json.load(open(f"infer2_{tag}.json")), json.load(open(f"band1_{btag}_zJ0.5.json"))
    lH, lB, lw = math.log10(i["H"]), b["log10_B1"], i["log10_wN"]
    print(f"{tag}: log10 H {lH:.2f}; B_1(1/2) 1e{lB:.2f} x w^N 1e{lw:.2f} = 1e{lB + lw:.2f} at x_l; gap {lH - lB - lw:+.2f} "
          f"decades; H over the state's max |F| {i['H'] / i['maxF_ref']:.2e}")
t = {}
for ln in open("runs_i.txt"):
    for name in ("ampl_D1000_ladder_a4_b326_K700", "ampl_D2000_a8_b326_K1300"):
        if ln.startswith(f"== {name} ") and (" start " in ln or " end " in ln):
            ts = datetime.strptime(" ".join(ln.split()[-2:])[:19], "%Y-%m-%d %H:%M:%S")
            t.setdefault(name, []).append(ts)
m1 = (t["ampl_D1000_ladder_a4_b326_K700"][1] - t["ampl_D1000_ladder_a4_b326_K700"][0]).total_seconds() / 60
m2 = (t["ampl_D2000_a8_b326_K1300"][1] - t["ampl_D2000_a8_b326_K1300"][0]).total_seconds() / 60
p = math.log(m2 / m1) / math.log(1300 / 700)
print(f"ampl wall times: K 700 {m1:.0f} min, K 1300 {m2:.0f} min; exponent p {p:.2f}")
for D in (4000, 8000, 20000):
    K = 1.3 * (D - 2) / 2
    print(f"  D {D}: K {K:.0f}, estimate {m2 * (K / 1300) ** p / 60:.0f} h")
