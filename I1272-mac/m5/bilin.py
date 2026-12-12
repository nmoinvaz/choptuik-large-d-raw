"""Zero of the bilinear interpolant of r_1 in each cell with winding != 0 (from TAG_grid.jsonl). Newton in (s, t)."""
import cmath, json, math, sys
tag = sys.argv[1]
pts = {}
for l in open(f"{tag}_grid.jsonl"):
    r = json.loads(l)
    if not r.get("fail") and r["r3"] < 0.1:
        pts[(r["i"], r["j"])] = (r["A"], r["w"], complex(*r["r1"]))
def dphi(a, b): return (cmath.phase(b) - cmath.phase(a) + math.pi) % (2 * math.pi) - math.pi
for (i, j) in sorted(pts):
    c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
    if not all(k in pts for k in c): continue
    n = round(sum(dphi(pts[c[k]][2], pts[c[(k + 1) % 4]][2]) for k in range(4)) / (2 * math.pi))
    if not n: continue
    r00, r10, r11, r01 = (pts[k][2] for k in c)
    s = t = 0.5
    for _ in range(50):
        f = (1-s)*(1-t)*r00 + s*(1-t)*r10 + s*t*r11 + (1-s)*t*r01
        fs = -(1-t)*r00 + (1-t)*r10 + t*r11 - t*r01
        ft = -(1-s)*r00 - s*r10 + s*r11 + (1-s)*r01
        det = (fs.conjugate()*ft).imag
        ds = -(f.real*ft.imag - f.imag*ft.real) / (fs.real*ft.imag - fs.imag*ft.real)
        dt = -(fs.real*f.imag - fs.imag*f.real) / (fs.real*ft.imag - fs.imag*ft.real)
        s, t = s + ds, t + dt
        if abs(ds) + abs(dt) < 1e-14: break
    A = pts[c[0]][0] + s * (pts[c[1]][0] - pts[c[0]][0]); w = pts[c[0]][1] + t * (pts[c[3]][1] - pts[c[0]][1])
    print(f"cell ({i},{j}) winding {n:+d}: bilinear zero s {s:.3f} t {t:.3f} -> A {A:.6f} w {w:.6f}")
