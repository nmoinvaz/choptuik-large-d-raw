"""relnoise_case.py DIR WF N KIND AMP SEEDS: one peak-stage case from the module in DIR, with the error model's rel list (tc.err_model) multiplied by
(1 + AMP randn) per entry for each seed (what another platform's log10, polyfit and pow do in the last bits)."""
import sys, time
import numpy as np
d, wf, n, kind, amp, seeds = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4], float(sys.argv[5]), [None if s == "none" else int(s) for s in sys.argv[6].split(",")]
sys.argv = ["pade_twin_peak.py"]
sys.path.insert(0, d)
import pade_twin_peak as P
pl = P.ts.size_targets(wf)
base = pl["chord2"][0]
fit, chk = P.ts.chord_cols(base, P.DPS_FIT, P.M_CONV, P.NMAX), P.ts.chord_cols(base, P.DPS_CHECK, P.M_CONV, P.NMAX)
rel0, info = P.tc.err_model(wf)
rows = []
for seed in seeds:
    rel = list(rel0)
    if seed is not None:
        rng = np.random.default_rng(seed)
        rel = [r * (1 + amp * float(z)) for r, z in zip(rel0, rng.standard_normal(len(rel0)))]
    t0 = time.time()
    out, _, _ = P.run_one(base, pl[kind][1], rel, n, P.M_PEAK, fit=fit, chk=chk)
    rows.append(out)
    print(f"seed {seed}: P_lo {out['P_lo']!r} P_hi {out['P_hi']!r} tau_ipm {out['tau_ipm']!r} thr {out['thr']} snap_t {out['snap_t']:.2e} ({time.time()-t0:.0f} s)", flush=True)
print(f"largest relative change of P_lo {max(abs(r['P_lo'] / rows[0]['P_lo'] - 1) for r in rows[1:]):.1e}, of P_hi {max(abs(r['P_hi'] / rows[0]['P_hi'] - 1) for r in rows[1:]):.1e}, of tau {max(abs(r['tau_ipm'] / rows[0]['tau_ipm'] - 1) for r in rows[1:]):.1e}")
