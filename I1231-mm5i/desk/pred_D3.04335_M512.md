# desk/pred_D3.04335_M512: D 3.04335 at M 512 on the tilted chart, mm5 (written before the solve)

Order: t5 hc (2026-12-12 ~06:15 UTC): independent check of I1231-dh170d's Delta(512), with the stored h_x, h'_x, tails recorded.
Machine: Mac mini M5 Pro (arm64, 18 cores), 6 threads (4 free for t5's build). Code: main 5ac6ba91d (pilot.py 65137b397), worktree
`~/Source/choptuik-i1231r6`, kernel and venv of `~/Source/choptuik-i1231r5` (hp built at 8e42ee38a; main's hp/src has changed since
and is not rebuilt: pilot.py's diff since 8e42ee38a is Python only). Seed: dh170's M 384 tilted state, resampled with build_seed_tilt.py
(selftest ok, `--mutate=1` exit 1), then every segment replanned (replan_seed.py, control exit 1): 3272 steps, valley 1358, as dh170's;
nodes differ from dh170's seed2 by up to 2e-14 (arm64 against x86 planner), zh and zl equal.
Checks before the run: `pilot.py --selftest_chart` on the D 3.043 M 320 state: exit 0, with `--mutate=noh` exit 1 (desk/selftest_chart*.txt).

## Predictions
1. Start |F| 1.78e-6 (dh170's 1.78e-6, mm5e's 1.78e-6; 1e-6 to 5e-6).
2. Calls: 4 (3 to 5); |F| after call 1: 3e-12 (1e-12 to 1e-9); lam 1, no pivot collapse.
3. Wall per call: 4.5 ks (3 to 8). Basis: mm5e M 512 calls 2.2 ks at 10 threads; x10/6 for 6 threads = 3.7 ks; the plan here has 3272 steps
   against dh170's per-step cost growth (its M 512 call 25.7 ks, 7.9 s per step on an i7-7700), so the upper range. Whole run 4 calls
   = 5 h (3.5 to 10 h). Cap: 12 h.
4. Peak RSS 3.5 GB (3 to 7: dh170's M 512 3.5 GB, mm5e's 6.5 GB).
5. Delta(512) - Delta(384): -8.6e-13 (dh170's -8.58e-13; range -8e-13 to -9.5e-13).
   Delta(384) = 2.4332179889888022966582918131218386273683575214737.
6. Delta(512) here minus dh170's 2.4332179889879445332614682581 (call 3; call 4 not yet read): |difference| below 1e-16, central 1e-17.
   Basis: re-solving the stored tilted states under another machine's h moved Delta by 5e-19 (D 3.043 M 320) and 5e-18 (D 3.04315 M 384).
   This is a comparison of two solves, not an error bar.
7. Tails (tails_pilot.py on the result, own chart from the stored h_x): tail_c and tail_h below 1e-30 (dh170's M 384: 3.3e-49, 1.8e-65);
   control at ks 40 above 1e-12; |F| recomputed on the stored h_x equals the recorded F bit for bit (the thing the h_x fix is meant to give).
8. Floor: the floor rule (cut under 10 with max|dz| at most 1e-12) ends the run at call 3 or 4.
