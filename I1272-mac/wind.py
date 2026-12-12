"""Winding of r_1's phase around each grid cell of the fixed-(A, w) M = 3 solves (a cell counts only when all four
corners solved S_3 to r_3 < 1e-3). Parses r_1 from the per-point logs."""
import cmath, glob, math, re, sys
d = sys.argv[1]
pts = {}
for f in glob.glob(d + "/A*_w*.log"):
    t = open(f).read()
    m = re.search(r"FIXED-A M 3: A ([0-9.]+)\s+w/w_inf ([0-9.]+).*r_1 ([-+][0-9.]+e[-+][0-9]+)([-+][0-9.]+e[-+][0-9]+)i", t)
    r3 = re.search(r"r_3 ([0-9.e+-]+)\s*$", t.strip().splitlines()[-1])
    if m and r3:
        pts[(round(float(m[1]), 4), round(float(m[2]), 4))] = (complex(float(m[3]), float(m[4])), float(r3[1]))
As = sorted({a for a, _ in pts}); Ws = sorted({w for _, w in pts})
def arg(z): return cmath.phase(z)
def dphi(z1, z2):
    d = arg(z2) - arg(z1)
    return (d + math.pi) % (2 * math.pi) - math.pi
print("cell (A lo-hi, w lo-hi): winding, largest edge phase step (deg)")
tot = 0
for i in range(len(As) - 1):
    for j in range(len(Ws) - 1):
        c = [(As[i], Ws[j]), (As[i + 1], Ws[j]), (As[i + 1], Ws[j + 1]), (As[i], Ws[j + 1])]
        if not all(k in pts and pts[k][1] < 1e-3 for k in c):
            continue
        steps = [dphi(pts[c[k]][0], pts[c[(k + 1) % 4]][0]) for k in range(4)]
        n = round(sum(steps) / (2 * math.pi))
        tot += n
        big = max(abs(s) for s in steps) * 180 / math.pi
        if n or big > 90:
            print(f"  A {As[i]}-{As[i+1]} w {Ws[j]}-{Ws[j+1]}: winding {n:+d}, max step {big:.0f}{'  COARSE' if big > 120 else ''}")
print("total winding over valid cells:", tot)
mins = sorted((abs(v[0]), k) for k, v in pts.items() if v[1] < 1e-3)[:4]
print("smallest |r_1| among valid points:", [(k, f"{a:.2e}") for a, k in mins])
# the boundary loop of the whole box, every grid point on it in order
bad = [k for k, v in pts.items() if v[1] >= 1e-3]
loop = [(a, Ws[0]) for a in As] + [(As[-1], w) for w in Ws[1:]] + [(a, Ws[-1]) for a in reversed(As[:-1])] + \
       [(As[0], w) for w in reversed(Ws[1:-1])]
if all(k in pts and pts[k][1] < 1e-3 for k in loop):
    st = [dphi(pts[loop[i]][0], pts[loop[(i + 1) % len(loop)]][0]) for i in range(len(loop))]
    print(f"boundary of A {As[0]}-{As[-1]} x w {Ws[0]}-{Ws[-1]}: winding {sum(st) / (2 * math.pi):+.3f}, "
          f"{len(loop)} points, largest step {max(abs(s) for s in st) * 180 / math.pi:.0f} deg; unsolved points {len(bad)}")
else:
    print("boundary has unsolved or missing points")
