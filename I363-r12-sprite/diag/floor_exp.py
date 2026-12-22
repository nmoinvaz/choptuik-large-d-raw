# where does the tuning's residual floor at x = 9.6i come from? one tune from the last record of sector 1, four settings
import sys, json, time, numpy as np
sys.path.insert(0, "/home/sprite/w363d/solver/inner_stokes")
import complex_amp as C, complex_amp_rays as R
D = "/home/sprite/choptuik-large-d-raw/I363-r12-sprite/R12K4/sector_R12_K4_1.jsonl"
q = R.read_records(D)[-1]
x0 = complex(*q["x"]); u0 = {3: (complex(*q["u"][0]), complex(*q["u"][1]))}
print("start", x0, "rho there", q["rho"], flush=True)
orig = C.CInner.jumps2
RT = [1e-12]
C.CInner.jumps2 = lambda self, r1s, r0=None, rtol=None: orig(self, r1s, r0, RT[0])
for x in (9.56j,):
  for name, rtol, margin, r1 in (("base", 1e-12, 12.0, 0.2), ("rtol 1e-13", 1e-13, 12.0, 0.2), ("margin 18", 1e-12, 18.0, 0.2), ("r1 0.25", 1e-12, 12.0, 0.25)):
    RT[0] = rtol; C.MARGIN = margin
    T = C.Tuner(3, 1.0); A = np.sqrt(x)
    guess = {3: (u0[3][0] * A, u0[3][1] * A)}
    t0 = time.time()
    v, r, bad = T.tune(A, guess, r1)
    print(f"x {x}  {name:11s} rho {bad:.2e}  F3/A {v[3][0] / A:.8f}  {time.time() - t0:.0f} s", flush=True)
