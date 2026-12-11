import sys, time, math, json
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
from flint import arb, ctx
gamma = sys.argv[1] if len(sys.argv) > 1 else "-1/18"
thmax_n = int(sys.argv[2]) if len(sys.argv) > 2 else 40
m = E.BGP(gamma)
g = float(__import__('fractions').Fraction(gamma))
alpha = math.acosh(1/math.sqrt(1+9*g))
th_list = []
th = 1.2
while th < thmax_n*math.pi:
    th_list.append(th); th += math.pi/8
rows = []
t0 = time.time()
for th in th_list:
    eps = alpha/th
    prec = int(math.pi/eps/math.log(2)) + 150
    try:
        G = E.shoot(m, repr(eps), 1, prec)
        ctx.prec = prec
        sg = 1 if G > 0 else (-1 if G < 0 else 0)
        rows.append((th, eps, sg))
    except Exception as ex:
        rows.append((th, eps, None)); print("fail", th, eps, ex)
print("scan seconds", round(time.time()-t0, 1))
roots = []
for (t1, e1, s1), (t2, e2, s2) in zip(rows, rows[1:]):
    if s1 and s2 and s1 != s2:
        roots.append((t1, t2))
print("gamma", gamma, "alpha", alpha, "sign changes", len(roots))
for i, (a, b) in enumerate(roots, 1):
    print(i, "theta in", round(a, 4), round(b, 4), " theta/pi", round(a/math.pi, 3), round(b/math.pi, 3))
json.dump({"gamma": gamma, "alpha": alpha, "rows": rows, "brackets": roots}, open(f"scan_bgp_{gamma.replace('/','_')}.json", "w"))
