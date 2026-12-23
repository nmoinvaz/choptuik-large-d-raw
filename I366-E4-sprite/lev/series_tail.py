# scratch: terms of lemma S's formal series at z = u* (E4), from b5_path_review.formal_series (the review's own series code)
import sys, os
sys.argv = ['x', 'flow', '--rp=0.139', '--ustar=0.01359556', '--r1=0.00888', '--L0=63.7']
sys.path.insert(0, os.path.expanduser('~/w366p/solver/proof'))
import b5_path_review as PR
from flint import acb, arb, ctx
Ys = PR.formal_series(acb(arb(PR.A_STAR)), acb(arb(PR.WF_STAR)), 80)
u = arb("0.01359556")
for name in ("P", "C"):
    ser = Ys[name]
    key = 1 if name == "P" else 0
    s = ser[key]
    terms = [abs(s[j]) * u ** j for j in range(80)]
    tf = [float(t.mid()) for t in terms]
    jmin = min(range(10, 80), key=lambda j: tf[j])
    print(name, "terms |c_j| u*^j at j = 20, 25, 30, 31, 35, 40, 50, 60, 79:", [f"{tf[j]:.2e}" for j in (20, 25, 30, 31, 35, 40, 50, 60, 79)], "smallest at", jmin, f"{tf[jmin]:.2e}")
