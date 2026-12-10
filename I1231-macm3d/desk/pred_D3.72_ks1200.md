# D 3.72 M 192, ks 1200, --jac=f64 (default; ks the only change), 8 threads, alone: predictions written 2026-12-10 12:42 UTC before the start (t5's order 12:41 UTC)
Resumes lift1231_p1_D3.7200_M192_ckpt.npz (ks 400 state after 2 damped calls; the fingerprint has no ks). Command: highm_check.py lift --M=192 --start=inputs/lift1231_D3.7200_M160.npz
--threads=8 --tag=lift1231 --no_dtau_timing --ks=1200 (the original command's other options), fresh --out out/lift_D3.72_ks1200.jsonl, run under tools/run_point.py.
t5's reading at ks 400/600/800/1000: tail_h 2.8e-11, 4.1e-16, 7.7e-21, 1.1e-25; |F| stays 2.2e-11 in block 13. Constant 0.946 per order: tail_h(1200) about 2e-30.
- Start |F| at ks 1200: 2.2e-11 (2e-11 to 2.5e-11), all in block 13: 85%.
- Call 1 is a full step (lam 1) and cuts |F| by 1e3 or more (to 1e-14 or below): 65%. The f64 Jacobian is an inexact one, so a cut of 1e3 to 1e8, not quadratic to 1e-25.
- Pass 1 (tol 1e-14) in 2 to 3 calls; re-plan; pass 2 to |F| <= 1e-28 in 2 to 3 calls. Converges in both passes: 55%.
  If call 1 stalls (cut under 10x): the stop rule ends it and I report: f64hg is next, not more ks.
- Wall per call: ks 400 calls were 184 s (4 threads, alone) to 218 s beside a lane; a residual costs 3x at ks 1000 (t5: 0.48 s to 1.43 s); at 8 threads a call 250 to 450 s. Prediction 350 s.
- Wall total: 5 to 6 calls plus a re-plan: 2000 s (1200 to 3500). Stop limit 2x: 4000 s.
- Peak RSS 1 to 3 GB (LU as at ks 400, 0.8 GB peak; series arrays 3x).
- Final: tail_h 2e-30 to 1e-28 (below the 1e-25 accept), tail_c below 1e-25.
- Delta(192) - Delta(160): the M 160 value is 3.4661423092873025 + 7.03e-18, the ks 400 iterate 3.466142309285946 (1.4e-12 away, still unconverged); my expectation for the converged
  step is 1e-16 (1e-17 to 1e-15): the 128 -> 160 step was -5.48e-15, divided by 50. Table err 1.3e-9 (M 80, dM neighbours); an estimator of the M-neighbour change, not a bound.
