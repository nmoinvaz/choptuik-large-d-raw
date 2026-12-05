# I1203-mm5/desk_tilt: desk check of mode_det on the tilted re-noded states (D 3.030 to 3.033), and t5's decision

Machine: mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203 (comment 7447029302, 2026-12-05 22:45 UTC).
A desk check: nothing was run on the solver. Basis: the states' metadata (`nodes`, `segs`, the json of each solve) read in `~/Source/choptuik-large-d-raw/I1153-macm3` and
`I1153-dh610/pilot`, the tilt code of #1153's wip branches (`set_tilt` in the Rust model, renode_python.rs:624), `hp/mode_matched.py`, and the per-det times of
`../D3.075/logs/root_m128.log` (450 to 570 s per D_m det at M′ 128, 4 threads). Cost figures are estimates by scaling, not measurements.

## Decision (t5, 2026-12-05 read at 22:45 UTC by the clock): neither for now, no adapter

The tilt lives only on #1153's wip branches, not merged, so an adapter now ports code that may still change. One root at D 3.030 costs 16 to 20 h on top of 1 to 2 days of work
for a step of 0.014 in D below 3.044. The account is near its weekly limit. t5 revisits (a) after #1153's tilt code is in main; macm3's M 384 solve at D 3.030 should exist by then
(a seeded run, converging if its call 1 goes as predicted), which would give the M 320 / M 384 pair this check found missing.

## Findings

Answer: mode_det cannot build D_m or D_out on the tilted states as it stands. D_m needs new code. D_out could be built but would give no verdict.

Same as lowD_states: the 21 nodes (0.000157 to 0.975, 20 segments, valley segment [0.01, 0.02]), the 4M-per-group layout, n = 4M(K+1).

Differs:
1. Tilt. The valley segment is marched in ξ with x = ξ + h(θ)β(ξ), β = 16 s²(1−s)², and p, m use x∓c−ωx_θ. Node states and other segments are unchanged. mode_det builds on plain x. h(θ) is rebuilt per state (`tilt_chart`, A 0.0025, κ 5.5). The tilt exists only on wip branches (3 commits); main's hpkernel lacks it.
2. Blocker. D_out's gate ratio falls with D: 5.1e-6 (3.3), 2.0e-7, 4.5e-8, 7.6e-12 (3.075), 1.3e-23 (3.05, bar 1e-20). By the trend it fails at 3.030 (not measured). The verdict must be D_m, which marches the valley segment inward, and the tilt code refuses inward segments (`set_tilt` returns an error for one, renode_python.rs:624 of the wip branch).
3. M. The states are uniform M 320 (3.031, 3.030) and M 384 (3.033, 3.032), not the τ-mapped M′ 96 to 160 of the grid. With 20 groups n = 25,600 (M 320) and 30,720 (M 384): 10.5 and 15.1 GB in double-double, from the formula, not measured.
4. Floors. Only D 3.030 M 320 meets 1e-27 (F 1.1e-28), and only on its stored plan (2103 tilted steps). On mode_det's own plan (4922 steps) F is 9e-12. D 3.032 M 384 is at 6.2e-13, stopped on tol. The adapter must feed the stored plan.

Cost, estimates and not measured:

| item | estimate | basis |
|---|---|---|
| adapter | 1 to 2 days of my work | port the tilt onto multishoot 5.3.2 and rebuild hp (31 min, 24 GB, local only); tilted inward valley march; stored-plan input; h on the state's grid; controls (h = 0 must reproduce the untilted det bit for bit, a mutated h must fail) |
| one D_m det at M 320 | 2.0 to 2.5 h at 4 threads | M′ 128's 450 to 570 s per det at n = 10,240, scaled by n³ (15.6×) |
| one root at D 3.030, about 8 dets | 16 to 20 h at 4 threads; 5 to 7 h at 12 if the LU scales linearly (not measured) | same |
| M 384 states | 1.7× the det time | n³ |

A root at one D and one M gives no resolution change. D 3.075's was +4.0e-07 in λ and the sequence grows toward D 3. There is no M 384 state at D 3.030 to pair with the M 320 one.

Options for you: (a) adapter, then one root at D 3.030; (b) skip it and do the I1078 M 384 remap check at 3.044375; (c) neither. I write no adapter until you decide.
