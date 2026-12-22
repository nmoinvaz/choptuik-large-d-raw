"""fscan.py WALK.jsonl K [K ...]: relative Newton step at the walk's accepted record K (negative: from the end), for several radii of the arc over r1.
The root of one analytic family must not depend on the arc; a singularity between two arcs shows as a step that is no longer small."""
import json, os, sys
sys.path.insert(0, os.getcwd())
from multiprocessing import Pool
import numpy as np
import complex_amp as C
import complex_amp_jac as J
recs = [r for r in (json.loads(l) for l in open(sys.argv[1]) if l.strip().endswith("}")) if r["stage"] != "fail"]


def one(a):
    k, f = a
    r = recs[k]; x = complex(*r["x"]); A = np.sqrt(x); u = np.array([complex(*r["u"][0]), complex(*r["u"][1])]); r1 = float(r.get("r1", C.r1_of(x)))
    J.ARC_FRAC = f
    F, Jm = J.jac_eval(A, u[0] * A, u[1] * A, r1)
    d = np.linalg.solve(Jm, F)
    return k, f, abs(x), r1, float(np.abs(d / (u * A)).max())


if __name__ == "__main__":
    jobs = [(int(k), f) for k in sys.argv[2:] for f in (1.0, 0.9, 0.8, 0.7, 0.6, 0.5)]
    with Pool(2) as p:
        for k, f, ax, r1, s in p.imap(one, jobs):
            print(f"record {k:3d} |x| {ax:.4f} r1 {r1:.4f} arc {f:.1f} r1: relative Newton step {s:.2e}", flush=True)
