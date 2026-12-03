"""#1107: the residual's tails (centre, horizon, inward steps) at stored states. usage: tails.py OUT TAG[,TAG...]"""
import sys, argparse
sys.path.insert(0, "/home/nathan/Source/choptuik-1107-frat/hp/i1107")
import numpy as np
from negn_march import all_states, make
out, tags = sys.argv[1], sys.argv[2].split(",")
prob, cfg = make(out, argparse.Namespace(mutate=None))
print("config: " + ", ".join("%s %s" % (k, cfg.get(k)) for k in ("M", "kc", "ks", "xm", "xh", "nsteps", "kt", "jP")))
for e_s, f, z, e, kr in sorted(all_states(out, tags), key=lambda s: -s[0]):
    prob.kr = kr
    F, dg = prob.residual(z, e, diag=True)
    print("%-18s e %.5f n %7.2f: max|F| %.2e  %s" % (f.rsplit("/", 1)[-1], e_s, 1 / e_s, float(np.max(np.abs(F[0] + F[1]))),
          " ".join("%s %.1e" % (k, v) for k, v in dg.items() if isinstance(v, float))), flush=True)
