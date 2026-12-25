"""startd2.py: size of the start data's second-derivative columns W0cols (midpoint, radius) per pair of directions of the
M = 5 chart, against the start's second-derivative truncation bound eta_d2 (certify_M2.start_data2). No integration."""
import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import arb, ctx
import certify_M2 as C2, certify_M as CM
M = 5
pstr, Cm, G, rec = C2.load_chart("/home/nathan/Source/out-360s5/boxes/chart_M5_s2b.json")
ws = ["1e-24", "1e-25"]
widths = [arb("1e-16"), arb("1e-16")] + [arb(ws[(i // 2) % len(ws)]) for i in range(M - 1)]
vals, cols, wcol, W0cols, info = C2.start_data2(M, pstr, Cm, G, widths)
print({k: info[k] for k in ("N", "eta", "eta_der", "eta_d2_bound", "hull_halfwidth") if k in info})
pairs = C2.C2.pair_list(M + 1)
for p, (j, k) in enumerate(pairs):
    mids = [abs(float(z.mid().real)) + abs(float(z.mid().imag)) for z in W0cols[p]]
    rads = [float(z.rad().upper()) if hasattr(z, "rad") else 0.0 for z in W0cols[p]]
    print(f"pair ({j},{k}) max|mid| {max(mids):.3e}  max rad {max(rads):.3e}  eta_d2/max|mid| {info['eta_d2_bound'] / max(mids + [1e-300]):.2e}")
