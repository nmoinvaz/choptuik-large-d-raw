"""verdict.py HP WHICH D FINAL.npz HELD.npz LO HI [REF]: #1326's rules on the state after harmonic 13. With REF, Delta must
equal it to 1e-20 and the held state's Delta must miss it; always, Delta must lie in LO..HI and the full residual (kfreeze
13, octo-double) be at most 1e-48."""
import sys
sys.path.insert(0, sys.argv[1])
import mpmath as mp
import numpy as np
from form_s import make_solver_s
from octo_corrector import delta_digits, load_o
mp.mp.dps = 60
_, _, which, D, fin, held, lo, hi = sys.argv[:8]
ref = sys.argv[8] if len(sys.argv) > 8 else None
z, m = load_o(fin)
d, dh = (mp.mpf(delta_digits(load_o(p)[0], 40)) for p in (fin, held))
s = make_solver_s(mp.mpf(m["D_str"]), int(m["M"]), list(m["nodes"]), kt=int(m.get("kt", 36)), kc=int(m["kc"]), ks=int(m["ks"]),
                  threads=4, kfreeze=13, segs=m["segs"], mob=float(m["hmob"]))
F = s.residual_s([np.ascontiguousarray(np.asarray(p)) for p in z])
nF = float(np.abs(np.asarray(F[0]) + np.asarray(F[1])).max())
ok = [("full residual <= 1e-48", nF <= 1e-48, f"{nF:.2e}"), (f"Delta in {lo}..{hi}", mp.mpf(lo) <= d <= mp.mpf(hi), mp.nstr(d, 40))]
if ref:
    ok += [("Delta - stored <= 1e-20", abs(d - mp.mpf(ref)) <= mp.mpf("1e-20"), mp.nstr(d - mp.mpf(ref), 4)),
           ("the held Delta misses that bar", abs(dh - mp.mpf(ref)) > mp.mpf("1e-20"), mp.nstr(dh - mp.mpf(ref), 4))]
for name, good, val in ok:
    print(f"  {'pass' if good else 'FAIL'}  {name}: {val}")
print(f"VERDICT {which} D {D}: {'PASS' if all(g for _, g, _ in ok) else 'FAIL'}")
