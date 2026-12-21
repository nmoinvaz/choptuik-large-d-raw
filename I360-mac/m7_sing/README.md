# m7_sing: y+'s singularities near the arc |xi| = 0.2 at M = 7 (not rigorous), and the covering probes

Machine: Nathan's MacBook Air M5 (python-flint 0.9.0, FLINT 3.6.0). Issue #360. t5, 2026-12-21, main 6a85d7fc
(solver/proof), each run under nice 10. None of this is rigorous: double-precision continuation (DOP853) and the root
test of `lemma6b1_estimate_M.py`, and a 256-bit Taylor-step continuation with the same right-hand side.

- `estimate_M{3,5,7}.{log,json}`: `python3 lemma6b1_estimate_M.py --M=<M> --json=...`, y+ along the start ray and the
  arcs |u| = rho, and the root-test radius at 18 points.
- `side_scan_M{5,7}.log`: `sing_side.py <M>` (here), the root-test radius at |u| = 20 to 40 and arg u from -0.4 to +0.4
  (A1 is arg u <= 0).
- `hp7_25.log`, `hp7_30.log`: `sing_hp.py 7 25 ...` and `sing_hp.py 7 30 ...` (here), the same radii at 256 bits with
  Taylor steps of order 60, each at most a quarter of the local radius.
- `probe_u44.log`: `lemma6b1_cover_M.py probe --M=7` with CONF[7]'s u_in set to 44 in a scratch copy (not committed).
- win2's probe at main's u_in = 25 is `I360-win2/m7_stage4/probe.log`.
