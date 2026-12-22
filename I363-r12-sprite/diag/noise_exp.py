# residual noise at fixed F: change of r_{+-3} between settings, in units of the F-change that would move r_3 by the same amount
import sys, numpy as np
sys.path.insert(0, "/home/sprite/w363d/solver/inner_stokes")
import complex_amp as C, complex_amp_rays as R
D = "/home/sprite/choptuik-large-d-raw/I363-r12-sprite/R12K4/sector_R12_K4_1.jsonl"
recs = R.read_records(D)
orig = C.CInner.jumps2
RT = [1e-12]
C.CInner.jumps2 = lambda self, r1s, r0=None, rtol=None: orig(self, r1s, r0, RT[0])
def res(x, u, rtol=1e-12, margin=12.0, eps=0.0, r1=0.2):
    RT[0] = rtol; C.MARGIN = margin
    A = np.sqrt(x)
    v = {3: (u[0] * A * (1 + eps), u[1] * A)}
    r = C.demixed(C.Fh_make(A, v, 3), 3, 1.0, (r1,))
    return np.array([r[r1][3], r[r1][-3]])
for target in (8.0, 9.0, 9.2, 9.508):
    q = min(recs, key=lambda q: abs(q["x"][1] - target))
    x = complex(*q["x"]); u = (complex(*q["u"][0]), complex(*q["u"][1]))
    r0 = res(x, u); r1 = res(x, u, eps=1e-7)
    dr = (r1 - r0) / 1e-7                     # d r_{+-3} / d ln F_3+ (relative change of F_3+)
    out = [f"x {x.imag:.3f}i  |r3|,|r-3| {abs(r0[0]):.1e} {abs(r0[1]):.1e}  |dr/dlnF3+| {abs(dr[0]):.1e} {abs(dr[1]):.1e}"]
    for name, kw in (("rtol 1e-13", dict(rtol=1e-13)), ("margin 16", dict(margin=16.0)), ("r1 0.22", dict(r1=0.22))):
        rr = res(x, u, **kw)
        out.append(f"{name}: change in r_3 {abs(rr[0] - r0[0]):.1e} = {abs(rr[0] - r0[0]) / abs(dr[0]):.1e} in ln F3+")
    print("  ".join(out), flush=True)
