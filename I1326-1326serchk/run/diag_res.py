import sys, math
sys.path.insert(0, "/Users/nathan/Source/choptuik-1326serchk/solver/inner_conv")
import series_state_check as s
from flint import arb, acb, ctx
ctx.prec = 300
st = s.State.load(sys.argv[1])
f = s.fields(st, st.J + 20, Lc=3 * st.M, Mz=st.M, Jz=st.J)
K, r1, r2 = s.residuals(st, f)
rows = []
for j, p in enumerate(r1):
    cs = p.coeffs()
    h = sum(float(v.abs_upper().mid()) for k, v in enumerate(cs) if abs(k - K) > st.M)
    kept = sum(float(v.abs_upper().mid()) for k, v in enumerate(cs) if abs(k - K) <= st.M)
    rows.append((j, kept, h))
size = sum(z * 0.25 ** j for j, z in enumerate(s.sizes(st)))
print("size", size, "sizes", [f"{z:.2e}" for z in s.sizes(st)[:8]])
print("norm harm/size", sum(h * 0.25 ** j for j, _, h in rows) / size)
for j, k, h in rows[:10] + rows[10::10]:
    print(j, f"kept {k*0.25**j/size:.2e} harm {h*0.25**j/size:.2e}")
for th in (0.1, 1.3, 2.9):
    z = acb(0, th).exp(); tot = acb(0)
    for j, p in enumerate(r1):
        tot += p(z) * arb("0.25") ** j if p.length() else 0
    tot *= z ** (-K)
    print("theta", th, "pointwise |r1|/size", float(tot.abs_upper().mid()) / size)
for x in (acb("0.25"), acb("-0.25"), acb(0, "0.25")):
    for mu in (st.M + 2, st.M + 6, 2 * st.M + 1):
        tot, ab = acb(0), 0.0
        for j, p in enumerate(r1):
            cs = p.coeffs()
            if K + mu < len(cs):
                tot += cs[K + mu] * x ** j
                ab += float(cs[K + mu].abs_upper().mid()) * 0.25 ** j
        print("x", x.str(3, radius=False), "mu", mu, f"value/size {float(tot.abs_upper().mid())/size:.2e} sum of terms/size {ab/size:.2e}")
