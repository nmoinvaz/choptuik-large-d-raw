# I1231-macm3c result (2026-12-10 11:31 UTC): blocked, 28 of 29 states carry no plan

Control (code a4abee4bb, venv-macm3-i1153b): passes. lift1231_D5.0000_M96.npz as it is reads none (|F| 1.1e-30, tail_h 1.5e-46);
with --ks=60 it reads horizon (|F| 6.3e-15, last block, tail_h 5.6e-14). Files: control.jsonl, control_ks60.jsonl.

States: fail_tails.py stops with "no segs in the meta" on all 28 *_fail.npz (their meta holds D, M, kc, ks, kt, nodes only).
Only the ckpt lift1231_D3.1250_M384_ckpt.npz (meta with segs) read: D 3.125, M 384, kc 100, ks 250, |F| 1.4e-27, none
(a converged checkpoint, not a stalled state; tail_c 2.0e-34, tail_h 2.8e-70). Files: fail_tails.jsonl (one row), fail_tails.log.

No reading of the 28 is made here. A plan recomputed from nodes (s.plan) would not be the plan the lift used.
The desk expectation (19 of 29 horizon) is not tested.
