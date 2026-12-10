# D 5.25 M 128 pilot: predictions, written 2026-12-10 11:39 UTC before the start
Command (run_point.py, HP choptuik-i1231m3b/hp): highm_check.py lift --M=128 --start=inputs/lift1231_D5.2500_M96.npz --threads=8 --tag=lift1231
--no_dtau_timing --kc=80 --ks=400 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7 --it_max=25 --jac=dd. Resumes lift1231_p1_D5.2500_M128_ckpt.npz
(p1 stalled at |F| 1.3e-13 at ks 200, run 2 of I1231-macm3b).
- Converges to |F| <= 1e-28 in both passes: 75%.
- Start |F| at ks 400: 3e-13 to 3e-11 (dh170: 2.5e-11 against 1.1e-11 at ks 200). First exact call full (lam 1), cuts at least 1e3: 70%.
- Calls: 2 in pass 1 (step plus check), 2 in pass 2: 4 exact calls, as dh170's D 5.0 and D 4.75.
- Wall: 4 exact calls of 150 to 260 s at 8 threads (dh170 158-276 s at 6 threads on another host) + one re-plan + the timing step: 1100 s (700 to 1500).
  The stop rule's limit is therefore 2200 s.
- Peak RSS 1.0 to 2.0 GB.
- tail_h at the end: below 1e-60 (dh170: 2.2e-80 at D 5.0, 1.9e-70 at D 4.75); tail_c 1e-55 or lower.
- Delta(M 128) - Delta(M 96) (M 96: 3.1643092589846247 + 1.5739e-16): 5e-21 in magnitude (1e-22 to 1e-19), from dh170's M 128 - M 96 at D 5.0 and 4.75 (-2e-20, +1.8e-19)
  scaled by this D's M 64 -> 96 change (-1.44e-15, against dh170's unknown); sign not predicted. Against the table err 4.0e-12 (kind dM, M 64 value): below it by 1e7.
- Stop rule fires: 15%.
