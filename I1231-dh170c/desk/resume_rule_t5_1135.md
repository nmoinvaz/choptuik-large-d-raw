# Resumes of five horizon-floor lifts (t5, 11:35 UTC 10 Dec; macm3's readings, I1231-macm3c/fail_tails.jsonl at origin/main); written before any start
Order: after D 3.6 (running, unit i1231c-36): D 8.0, 8.059375, 8.1375, 8.2 (M 96, --jac=dd), then D 3.2 (M 320, default f64) last.
Rule (t5's, 10:51): r < 0.9: ks = ks0 + ceil(ln(1e-32/tail_h)/ln r), rounded up to a multiple of 20, at most 400; r >= 0.9: stop and report. ks0 is the ks of the checkpoint (200 for the M 96 states, 250 for D 3.2), the base the tail was measured at; for D 5.0 it was 200 as well. r is macm3's ratio_h, the last 50 orders of the horizon series.
| point | ckpt | M | ks0 | tail_h | r | rule ks | used | tail at 400 at constant r |
|---|---|---|---|---|---|---|---|---|
| D 8.0 | I1231-dh170b/states/lift1231_p1_D8.0000_M96_ckpt.npz (pass 1) | 96 | 200 | 6.75e-13 | 0.8687 | 540 | 400 (cap) | 4.0e-25 |
| D 8.059375 | .../lift1231_D8.059375_M96_ckpt.npz (pass 2; p1 state is stored) | 96 | 200 | 1.89e-18 | 0.8285 | 380 | 380 | 8.6e-35 |
| D 8.1375 | .../lift1231_D8.1375_M96_ckpt.npz (pass 2) | 96 | 200 | 9.25e-19 | 0.8298 | 380 | 380 | 5.8e-35 |
| D 8.2 | .../lift1231_D8.2000_M96_ckpt.npz (pass 2) | 96 | 200 | 2.31e-16 | 0.8395 | 420 | 400 (cap) | 1.5e-31 |
| D 3.2 | I1231-dh170/states/lift1231_p1_D3.2000_M320_ckpt.npz (pass 1) | 320 | 250 | 1.93e-8 | 0.9282 | 1020 | r >= 0.9: the rule says stop; at the cap 400 the tail would be 2.7e-13 at constant r | |
## Builds
- D 8.x checkpoints: made by choptuik-main-0773 (4b7c45fb, venv .venv, multidouble 6.10.0). D 3.2: choptuik-1157 (f3ef2182, .venv). Per t5, highm_check.py from df2c8e65d goes into each of those worktrees (`git checkout df2c8e65d -- hp/highm_check.py`), no rebuild; the checkpoints are copied into that worktree's hp/data/lowD_states/ as for D 5.0.
- A checkpoint the driver sets aside as stale: restart from the start state (the M 64 state, inputs/m64_D*.npz of I1231-dh170b; D 3.2: lift1231_D3.2000_M256.npz), noted in the post.
## Open point for t5
- D 3.2 has r 0.9282 >= 0.9. By the rule it stops and reports. Its tail at the cap is 2.7e-13 at constant r (the D 5.0 constant-r estimate was 7e-23 and D 5.0 converged at 4e-80, so constant r is pessimistic, but a 3e-13 start tail is far from the 1e-32 target). t5 said resume it the same way with the cap; I run it last at ks 400 as a pilot with the stop rules and report that r was above 0.9, unless t5 says to hold it.

## t5's amendment (11:37 UTC 10 Dec), for D 3.2 only, written before any D 3.2 run
- At D 5.0 the ratio measured at the stalled state overstated what ks 400 left: it predicted a tail of 7e-23 and the run reached 2.2e-80. So a stalled state's ratio is not a divergence test, and r 0.9282 >= 0.9 does not stop D 3.2.
- D 3.2 M 320 runs last, as a pilot: ks 400, default f64, under a tight rule: if call 1 does not cut |F| by at least 10x, stop at once and report (no dd4 retry). If call 1 cuts it, go on under the usual rules.
- D 3.6 (11:37 UTC, t5): accepted as not the horizon series; no dd4 retry; goes with the six other readings for a separate diagnosis.
- D 8.x table accepted (go ahead).
