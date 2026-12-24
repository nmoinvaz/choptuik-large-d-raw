import sys, cmath, math, io, contextlib
sys.path.insert(0, ".")
import boxcount, glob, json
pts = {}
for f in ("new5/seed_grid.jsonl", "new5/grid.jsonl"):
    for line in open(f):
        r = json.loads(line)
        if r["status"] == "converged":
            pts[round(float(r["A"]), 6), round(float(r["w"]), 9)] = (complex(float(r["r1"][0]), float(r["r1"][1])), f)
for f in glob.glob("edge/*.json") + glob.glob("line/*.json"):
    d = json.load(open(f))
    if d["status"] == "converged":
        pts[round(float(d["A"]), 6), round(float(d["w"]), 9)] = (boxcount.final(d), f)
for k in sorted(pts):
    if abs(k[1] - 0.552467316) < 1e-8 or abs(k[1] - 0.452467316) < 1e-8 or k[0] in (6.0, 7.3):
        z, f = pts[k]
        q = z * cmath.exp(1j * math.radians(26.6))
        print(f"{k[0]:.6f} {k[1]:.9f} {q.real:+.3e} {q.imag:+.3e} {math.degrees(cmath.phase(q)):+8.2f} {f}")
