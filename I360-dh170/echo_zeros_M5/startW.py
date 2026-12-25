"""startW.py SCALE OUT: start_data2's W0 midpoints for the 8 mixed pairs (j in 0,1 outer; k = 2..5 inner) with the box widths of
the stored run times SCALE (outer 1e-16, inner 1e-24, 1e-25, 1e-24, 1e-25), at 320 bits as strings of 70 digits, and the first variations."""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
from flint import arb, acb, ctx
import certify_M2 as C2, certify_M as CM
M = 5; m = 6
sc = arb(sys.argv[1])
pstr, Cm, G, rec = C2.load_chart("/home/nathan/Source/out-360s5/boxes/chart_M5_s2b.json")
widths = [arb("1e-16") * sc, arb("1e-16") * sc] + [x * sc for x in (arb("1e-24"), arb("1e-25"), arb("1e-24"), arb("1e-25"))][:M - 1]
vals, cols, wcol, W0cols, info = C2.start_data2(M, pstr, Cm, G, widths)
ctx.prec = 320
pairs = C2.C2.pair_list(m)
out = {"scale": sys.argv[1], "N": info["N"]}
for j in (0, 1):
    for k in range(2, m):
        w = W0cols[pairs.index((j, k))]
        out[f"{j},{k}"] = [[z.real.mid().str(70, radius=False), z.imag.mid().str(70, radius=False), float(z.real.rad())] for z in w]
json.dump(out, open(sys.argv[2], "w"))
print("done", flush=True)
