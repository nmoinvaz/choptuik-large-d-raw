# I1231-macm3c result (2026-12-10 11:34 UTC)

Code main a4abee4bb (hp/i1231/fail_tails.py), venv-macm3-i1153b, --threads=6. Each state ran in about 1 s to 9 s; none hit the 15 min limit.
The readings are of the checkpoints (<name>_ckpt.npz, the last accepted step, saved with its plan), not of the fail states,
whose meta holds no plan (first pass, pass1_fail_states/: "no segs in the meta" on all 28).

Control (planted): lift1231_D5.0000_M96.npz as it is reads none (max F 1.1e-30, tail_h 1.5e-46); with --ks=60 it reads horizon
(max F 6.3e-15, last block, tail_h 5.6e-14). Both as required. Files control.jsonl, control_ks60.jsonl.

## Readings of the 26 checkpoints (fail_tails.jsonl; ratio_h is a per-order ratio of the horizon series' terms over its last 50 orders)

| D | M | kc | ks | max abs F | block (of last) | tail_h | ratio_h | reading | note |
|---|---|---|---|---|---|---|---|---|---|
| 3.08125 | 384 | 100 | 250 | 1.4e-28 | 19 (19) | 4.8e-35 | 0.737 | none | converged ckpt: the lift failed after its last accepted step |
| 3.0875 | 384 | 100 | 250 | 1.2e-28 | 19 (19) | 1.1e-40 | 0.695 | none | converged ckpt: the lift failed after its last accepted step |
| 3.1 | 512 | 100 | 250 | 2.1e-28 | 6 (19) | 8.8e-47 | 0.682 | none | converged ckpt: the lift failed after its last accepted step |
| 3.125 | 384 | 100 | 250 | 1.4e-27 | 0 (18) | 2.8e-70 | 0.529 | none | converged ckpt: the lift failed after its last accepted step |
| 3.175 | 320 | 100 | 250 | 2.4e-08 | 4 (17) | 1.0e-10 | 0.891 | other | block 4, not an end block |
| 3.2 | 320 | 100 | 250 | 1.6e-09 | 17 (17) | 1.9e-08 | 0.928 | horizon |  |
| 3.6 | 192 | 100 | 250 | 2.5e-09 | 1 (13) | 5.7e-11 | 0.919 | other | block 1, not an end block |
| 3.72 | 192 | 100 | 250 | 1.9e-11 | 13 (13) | 6.2e-11 | 0.888 | horizon |  |
| 3.74 | 192 | 100 | 250 | 3.4e-12 | 13 (13) | 3.2e-11 | 0.889 | horizon |  |
| 3.75 | 192 | 100 | 250 | 1.6e-11 | 13 (13) | 4.6e-11 | 0.893 | horizon |  |
| 3.76 | 192 | 100 | 250 | 1.1e-11 | 13 (13) | 8.3e-11 | 0.906 | horizon |  |
| 3.78 | 192 | 100 | 250 | 2.2e-12 | 13 (13) | 5.1e-11 | 0.897 | horizon |  |
| 3.8 | 192 | 100 | 250 | 3.6e-12 | 13 (13) | 1.5e-11 | 0.891 | horizon |  |
| 4.25 | 128 | 80 | 200 | 5.3e-25 | 11 (11) | 1.0e-23 | 0.779 | horizon | |F| F within 25x of the 1e-25 cut |
| 4.75 | 128 | 80 | 200 | 1.1e-10 | 11 (11) | 1.6e-10 | 0.885 | horizon |  |
| 5.25 | 128 | 80 | 200 | 1.3e-13 | 11 (11) | 4.7e-13 | 0.860 | horizon |  |
| 5.5 | 128 | 80 | 200 | 7.4e-13 | 11 (11) | 5.7e-12 | 0.878 | horizon |  |
| 5.75 | 128 | 80 | 200 | 1.5e-16 | 11 (11) | 5.6e-16 | 0.851 | horizon |  |
| 7.5 | 96 | 80 | 200 | 8.9e-25 | 11 (11) | 1.0e-47 | 0.584 | other | last block, but tail_h under 0.1 of max F |
| 7.55926 | 96 | 80 | 200 | 6.2e-25 | 11 (11) | 1.8e-48 | 0.579 | other | last block, but tail_h under 0.1 of max F |
| 7.75 | 96 | 80 | 200 | 1.1e-21 | 11 (11) | 1.7e-34 | 0.682 | other | last block, but tail_h under 0.1 of max F |
| 7.87793 | 96 | 80 | 200 | 1.0e-19 | 11 (11) | 6.4e-27 | 0.744 | other | last block, but tail_h under 0.1 of max F |
| 8 | 96 | 80 | 200 | 4.5e-14 | 11 (11) | 6.7e-13 | 0.869 | horizon |  |
| 8.05937 | 96 | 80 | 200 | 5.7e-19 | 11 (11) | 1.9e-18 | 0.828 | horizon |  |
| 8.1375 | 96 | 80 | 200 | 7.3e-19 | 11 (11) | 9.3e-19 | 0.830 | horizon |  |
| 8.2 | 96 | 80 | 200 | 8.1e-17 | 11 (11) | 2.3e-16 | 0.839 | horizon |  |

Not read (no checkpoint): I1231-dh370b D 3.068750 M 512; I1231-macm3b p1 D 4.2500 M 96; I1231-macm3b p1 D 4.5000 M 160.

## Count against desk.md (expected 19 of 26 horizon, 3 centre, about 7 other, no none)

| reading | expected | read |
|---|---|---|
| horizon | 19 | 16 |
| centre | 3 | 0 |
| none | 0 | 4 |
| other | 7 | 6 |

The rule in desk.md (at least 12 of the 29 read horizon) is met: 16 of 26. All 16 sit in the last block. The 4 none are converged
checkpoints (max F 1.4e-27 and below) of the low-D M 384 and M 512 lifts, so those lifts failed after the last accepted step,
not at a series floor. No state read centre. Of the 6 other, 4 are the M 96 D 7.5 to 7.88 checkpoints, whose max F (9e-25 to 1e-19)
sits in the horizon block with a tail_h far below it (ratio_h 0.58 to 0.74): a floor that is not the series tail. D 3.175 (M 320)
and D 3.6 (M 192) have their largest residual in an interior block.

Caveats. The reading is of the last accepted step, not of the step that stalled. D 4.25 M 128 reads horizon with max F 5.3e-25,
only 5x the none cutoff, and tail_h 1.0e-23 above it. The 0.1 threshold and the 1e-25 cut are fail_tails.py's own rules.
Reading "horizon" says the tail at the state's ks is at least 0.1 of the residual; it does not say a larger ks converges the lift
(dh170 showed that for D 5.0 M 128 and D 4.75 only).
