# the sharp onset of rho at arg x = 0.445 on |x| = 12 (K = 4 sector 0): what changes in the residual's evaluation between two neighbours?
import sys, numpy as np
sys.path.insert(0, "/home/sprite/w363d/solver/inner_stokes")
import complex_amp as C, complex_amp_rays as R, inner_np as I
recs = [q for q in R.read_records("/home/sprite/choptuik-large-d-raw/I363-r12-sprite/R12K4/sector_R12_K4_0.jsonl") if q["stage"].startswith("arc")]
orig = C.CInner.jumps2
RT = [1e-12]
C.CInner.jumps2 = lambda self, r1s, r0=None, rtol=None: orig(self, r1s, r0, RT[0])
def evalF(x, p, rtol=1e-12, margin=12.0, r1=None):
    RT[0] = rtol; C.MARGIN = margin
    A = np.sqrt(x); r1 = r1 or C.r1_of(x)
    Fh = C.Fh_make(A, {3: (p[0], p[1])}, 3)
    m = C.CInner(3, I.W0, Fh)
    J, info = m.jumps2((r1,), None, rtol)
    r = C.demixed(Fh, 3, 1.0, (r1,))
    return np.array([r[r1][3], r[r1][-3]]), info
for arg in (0.40, 0.430, 0.442, 0.448, 0.463):
    q = min(recs, key=lambda q: abs(np.angle(complex(*q["x"])) - arg))
    x = complex(*q["x"]); A = np.sqrt(x); p = np.array([complex(*q["u"][0]), complex(*q["u"][1])]) * A
    f0, info = evalF(x, p)
    f1, _ = evalF(x, p, rtol=1e-13); f2, _ = evalF(x, p, margin=16.0)
    print(f"arg {np.angle(x):.3f} rho(rec) {q['rho']:.0e}  r1 {C.r1_of(x)}  r0 {info[0]:.4f} series jt {info[1]} terr {info[2]:.1e}  |F| {np.abs(f0).max():.1e}  d(rtol) {np.abs(f1-f0).max():.1e}  d(margin) {np.abs(f2-f0).max():.1e}", flush=True)
