"""tilt_test.py DIR PROBLEM: the whitening basis T's float64 bits perturbed by 1e-16 relative per entry (what another platform's SVD does):
the bound and the twin of the problem, under three perturbations, from the module in DIR."""
import sys, time
import numpy as np
d, which = sys.argv[1], sys.argv[2]
sys.argv = ["pade_twin_peak.py"]
sys.path.insert(0, d)
import pade_twin_peak as P
orig_svd = np.linalg.svd
state = {"seed": None}
def svd(a, full_matrices=False, **kw):
    Pm, sv, Qh = orig_svd(a, full_matrices=full_matrices, **kw)
    if state["seed"] is not None:
        rng = np.random.default_rng(state["seed"])
        Qh = Qh * (1 + 1e-16 * (rng.standard_normal(Qh.shape) + 1j * rng.standard_normal(Qh.shape)))
    return Pm, sv, Qh
np.linalg.svd = svd
if which == "sep":
    Phi, A, b, exact = P.planted_separable(P.DPS_FIT)
    args = (Phi, A, b, P.DPS_FIT)
    run = lambda: P.peak_min(*args)
else:
    wf = 1.0
    c2, _ = P.tc.plant(wf, "chord2"); rel, _ = P.tc.err_model(wf); target = P.tc.planted_target(c2, 8)
    run = lambda: P.run_one(c2, target, rel, P.ts.N23, P.M_PEAK, 1, True)[0:1] + (None, None, None)
rows = []
for seed in (None, 1, 2, 3):
    state["seed"] = seed
    t0 = time.time()
    out = run()[0]
    rows.append(out)
    print(f"seed {seed}: P_lo {out['P_lo']:.16e} P_hi {out['P_hi']:.16e} thr {out['thr']} snap_t {out['snap_t']:.2e} stages {out['stages']} ({time.time()-t0:.0f} s)", flush=True)
rel = lambda k: max(abs(r[k] / rows[0][k] - 1) for r in rows[1:])
print(f"largest relative change over the perturbations: P_lo {rel('P_lo'):.1e}, P_hi {rel('P_hi'):.1e}")
