# I1328-modes-dh170: growing modes and checks of the RT shooting solver, D 4, 8 and 12

Machine: dh170-fedora (3 threads), 2026-12-24 to 25. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328.

Runs of `rtshoot modes`, `resid` and `newton` (solver/rt/shoot of the code repository) and of solver/rt/rt_shoot_*.py. What
follows from them is in solver/rt/data/rt_modes.csv, rt_boxes.csv and rt_values.csv, and in notes/RT_FORMULATION.md section 17.

The programs were built from the branch wip/rt-check while the modes command was still the patch tests/modes_jac.patch;
src/modes.rs gives the same digits, contour files and Jacobians (compared at D 4, M 16). `rtshoot_big` differs from
`rtshoot_ref` only in the compiled numbers of points.

- `bey/`: `a_*`, `b_*`, `s1_*` the columns M^-1 V on an ellipse (`--beyn`); `v_*` the zeros' vectors read from them, `l_*` vectors
  moved to a larger M, `r_*`, `t_*`, `x_*` refined ones, `w_*` starts made from other vectors. Format: solver/rt/shoot/src/modes.rs.
- `s2/`, `st/`, `hs/`, `got/`, `near0/`, `d20/`: states (`.rts`, read by solver/rt/rt_shoot.py). `s1_` is the first solution, `s2_` the
  second. Many are cut down from a larger M and not solved: the column state_residual of rt_modes.csv says which.
- `jobs/`: the queue of 2026-12-25, a log and a script each.
- `*.sh`: the scripts as they ran. Paths are the machine's.
- The first contour at D 12 (`bey/a_s2_d12_M32.bin`, half-axis 0.32) is noise and nothing uses it: the determinant grows too much
  across it. The small ones (`a_d12e*`) replace it.
- `box/`: the states of `jobs/88_d4_M24.log`, `90_d3003_M48.log` (signs at D 3.003 with the new plan) and `92_ring.log` (det M on ellipses at D 4).

**The plan of the steps.** Until 11:40 UTC on 2026-12-25 `rtshoot modes` used the solver's plan of Taylor steps (order 40, 1e-30), which
is too coarse for det M at some states: the second solution at D 12 (M 32 and 48) and the solved state at D 3.003, M 48. The boxes
and scans of those states there must not be used (`jobs/10_d12scan.log`, `80_d12box_M32.log`,
`84_d12box_M32fine.log`); `jobs/82_d12z.log` refines a zero found with that plan, which may be a false one. Later runs use order 60 and 1e-38 and print the ratio to a coarser plan.

## Runs

Times are UTC. The command is the arguments of `rtshoot modes` unless it names another.

| log | command | start | result |
|---|---|---|---|
| after8.log | `s2/s2_d8_M16.rts --box=0.05,2.5,-0.05,0.55` | 01:39:14 | D 8 M 16; no exit code (stopped or running) |
| bey.log | `got/d4_M16.rts --beyn=0.65,0.25,0.62,0.42,48,16 --out=bey/s1_d4_M16.bin` | 00:51:21 | D 4 M 16; 48 points, 16 columns; exit 0 |
| bey.log | `got/d4_M24.rts --beyn=0.65,0.25,0.62,0.42,48,16 --out=bey/s1_d4_M24.bin` | 00:54:04 | D 4 M 24; no exit code (stopped or running) |
| bey/q_d12_M48.log | `s2/s2_d12_M48.rts --vectors=bey/l2_d12_M48.bin --refine=3 --out=bey/q_d12_M48.bin` | 11:20:31 | D 12 M 48; 2 vectors; exit 0 |
| bey/q_s2_d12_M32.log | `s2/s2_d12_M32.rts --vectors=bey/r_s2_d12_M32.bin --refine=2 --out=bey/q_s2_d12_M32.bin` | 11:18:54 | D 12 M 32; 2 vectors; exit 0 |
| bey/r_d12e1_M32.log | `s2/s2_d12_M32.rts --vectors=bey/v_d12e1_M32.bin --refine=2 --out=bey/r_d12e1_M32.bin` | 05:21:49 | D 12 M 32; 1 vectors; exit 0 |
| bey/r_d12e1_M48.log | `s2/s2_d12_M48.rts --vectors=bey/l_d12e1_M48.bin --refine=2 --out=bey/r_d12e1_M48.bin` | 05:37:28 | D 12 M 48; 1 vectors; exit 0 |
| bey/r_d12e2_M32.log | `s2/s2_d12_M32.rts --vectors=bey/v_d12e2_M32.bin --refine=2 --out=bey/r_d12e2_M32.bin` | 05:26:02 | D 12 M 32; 1 vectors; exit 0 |
| bey/r_d12e2_M48.log | `s2/s2_d12_M48.rts --vectors=bey/l_d12e2_M48.bin --refine=2 --out=bey/r_d12e2_M48.bin` | 05:42:12 | D 12 M 48; 1 vectors; exit 0 |
| bey/r_d12e3_M32.log | `s2/s2_d12_M32.rts --vectors=bey/v_d12e3_M32.bin --refine=2 --out=bey/r_d12e3_M32.bin` | 05:30:07 | D 12 M 32; 1 vectors; exit 0 |
| bey/r_d12e3_M48.log | `s2/s2_d12_M48.rts --vectors=bey/l_d12e3_M48.bin --refine=2 --out=bey/r_d12e3_M48.bin` | 05:46:24 | D 12 M 48; 1 vectors; exit 0 |
| bey/r_d12e4_M32.log | `s2/s2_d12_M32.rts --vectors=bey/v_d12e4_M32.bin --refine=2 --out=bey/r_d12e4_M32.bin` | 05:34:30 | D 12 M 32; 2 vectors; exit 0 |
| bey/r_d12e4_M48.log | `s2/s2_d12_M48.rts --vectors=bey/l_d12e4_M48.bin --refine=2 --out=bey/r_d12e4_M48.bin` | 05:50:20 | D 12 M 48; 2 vectors; exit 0 |
| bey/r_d4_M16.log | `got/d4_M16.rts --vectors=bey/v_d4_M16.bin --refine=2 --out=bey/r_d4_M16.bin` | 01:17:39 | D 4 M 16; 9 vectors; exit 0 |
| bey/r_d4_M24.log | `got/d4_M24.rts --vectors=bey/v_d4_M24.bin --refine=2 --out=bey/r_d4_M24.bin` | 01:21:05 | D 4 M 24; 9 vectors; exit 0 |
| bey/r_e8_M64.log | `near0/e8_M64.rts --vectors=bey/v_e8_M64.bin --refine=2 --out=bey/r_e8_M64.bin` | 08:30:53 | D 3.000078717 M 64; 1 vectors; no exit code (stopped or running) |
| bey/r_g8.log | `s2/s2_d8_M32.rts --vectors=bey/l_g8.bin --refine=2 --out=bey/r_g8.bin` | 05:16:53 | D 8 M 32; 1 vectors; exit 0 |
| bey/r_s2_d12_M32.log | `s2/s2_d12_M32.rts --vectors=bey/v_s2_d12_M32.bin --refine=2 --out=bey/r_s2_d12_M32.bin` | 05:07:10 | D 12 M 32; 2 vectors; exit 0 |
| bey/r_s2_d12_M48.log | `s2/s2_d12_M48.rts --vectors=bey/l_s2_d12_M48.bin --refine=2 --out=bey/r_s2_d12_M48.bin` | 05:09:05 | D 12 M 48; no exit code (stopped or running) |
| bey/r_s2_d8_M16.log | `s2/s2_d8_M16.rts --vectors=bey/v_s2_d8_M16.bin --refine=3 --out=bey/r_s2_d8_M16.bin` | 02:04:37 | D 8 M 16; 5 vectors; exit 0 |
| bey/r_s2_d8_M24.log | `s2/s2_d8_M24.rts --vectors=bey/l_s2_d8_M24.bin --refine=3 --out=bey/r_s2_d8_M24.bin` | 02:07:06 | D 8 M 24; 5 vectors; exit 0 |
| bey/r_s2_d8_M32.log | `s2/s2_d8_M32.rts --vectors=bey/l_s2_d8_M32.bin --refine=3 --out=bey/r_s2_d8_M32.bin` | 02:12:49 | D 8 M 32; 5 vectors; exit 0 |
| bey/t_s2_d8_M16.log | `s2/s2_d8_M16.rts --vectors=bey/s_s2_d8_M16.bin --refine=6 --out=bey/t_s2_d8_M16.bin` | 01:39:59 | D 8 M 16; 3 vectors; exit 0 |
| bey/t_s2_d8_M24.log | `s2/s2_d8_M24.rts --vectors=bey/s_s2_d8_M24.bin --refine=6 --out=bey/t_s2_d8_M24.bin` | 02:04:22 | D 8 M 24; no exit code (stopped or running) |
| bey2.log | `got/d4_M16.rts --box=0.085,0.125,0.48,0.52 --trend=1` | 00:59:13 | D 4 M 16; box 0.085..0.125 + (0.48..0.52)i: -1; exit 0 |
| bey2.log | `got/d4_M16.rts --beyn=0.45,0.25,0.85,0.55,64,24 --out=bey/a_d4_M16.bin` | 01:00:26 | D 4 M 16; 64 points, 24 columns; exit 0 |
| bey2.log | `got/d4_M16.rts --vectors=bey/v_d4_M16.bin` | 01:02:46 | D 4 M 16; exit 0 |
| bey2.log | `got/d4_M24.rts --beyn=0.45,0.25,0.85,0.55,64,24 --out=bey/a_d4_M24.bin` | 01:03:05 | D 4 M 24; 64 points, 24 columns; exit 0 |
| bey2.log | `got/d4_M24.rts --vectors=bey/v_d4_M24.bin` | 01:10:24 | D 4 M 24; exit 0 |
| bey2.log | `got/d4_M32_coef.rts --rates=0.17,0.73 --mutate=coef` | 01:11:25 | D 4 M 32; rate 0.1683944941824876; no exit code (stopped or running) |
| box24_n.log | `s2/s2_d8_M24.rts --box=0.04,2.5,-0.05,0.55` | 03:36:56 | D 8 M 24; box 0.04..2.5 + (-0.05..0.55)i: -4; exit 0 |
| box24_n.log | `got/d4_M24.rts --box=1.1,2.5,-0.05,0.55` | 04:14:03 | D 4 M 24; box 1.1..2.5 + (-0.05..0.55)i: 0; exit 0 |
| box24_n.log | `got/d4_M24.rts --box=0.05,1.1,-0.05,0.55` | 04:21:29 | D 4 M 24; box 0.05..1.1 + (-0.05..0.55)i: 2; exit 0 |
| box24_n.log | `s2/s2_d8_M24.rts --box=0.2031,0.2091,0.497,0.503` | 04:34:05 | D 8 M 24; box 0.2031..0.2091 + (0.497..0.503)i: -1; exit 0 |
| cnt.log | `got/d4_M16.rts --box=0.2,0.7,-0.05,0.55` | 00:00:26 | D 4 M 16; box 0.2..0.7 + (-0.05..0.55)i: 0; exit 0 |
| cnt.log | `got/d4_M16.rts --box=0.05,1.1,-0.05,0.55` | 00:02:59 | D 4 M 16; box 0.05..1.1 + (-0.05..0.55)i: 2; exit 0 |
| cnt.log | `got/d4_M24.rts --box=0.05,1.1,-0.05,0.55` | 00:07:56 | D 4 M 24; no exit code (stopped or running) |
| cnt3.log | `got/d4_M16.rts --scan=0.1,1.0,6 --lu=dense` | 00:24:41 | exit 2 |
| cnt3.log | `got/d4_M16.rts --scan=0.1,1.0,6` | 00:24:41 | D 4 M 16; 6 signs; exit 0 |
| cnt3.log | `got/d4_M24.rts --scan=0.1,1.0,3 --lu=dense` | 00:24:59 | exit 2 |
| cnt3.log | `got/d4_M24.rts --scan=0.1,1.0,3` | 00:24:59 | D 4 M 24; 3 signs; exit 0 |
| cnt3.log | `got/d4_M16.rts --box=0.2,0.7,-0.05,0.55` | 00:25:23 | D 4 M 16; no exit code (stopped or running) |
| cnt4.log | `got/d4_M16.rts --scan=0.1,1.0,6 --lu=dense` | 00:33:01 | D 4 M 16; 6 signs; exit 0 |
| cnt4.log | `got/d4_M16.rts --scan=0.1,1.0,6 --time=1` | 00:33:18 | D 4 M 16; 6 signs; exit 0 |
| cnt4.log | `got/d4_M16.rts --scan=0.1,1.0,6 --time=1 --poly=16 --span=0.05,1.25` | 00:33:35 | D 4 M 16; exit 2 |
| cnt4.log | `got/d4_M16.rts --poly=6 --span=0.05,1.25` | 00:34:09 | D 4 M 16; exit 2 |
| cnt4.log | `got/d4_M16.rts --poly=20 --span=0.05,1.45 --box=0.2,0.7,-0.05,0.55` | 00:34:28 | D 4 M 16; exit 2 |
| cnt4.log | `got/d4_M24.rts --poly=20 --span=0.05,1.45 --box=0.05,1.4,-0.05,0.55 --rates=0.73,0.17` | 00:35:09 | D 4 M 24; no exit code (stopped or running) |
| cnt5.log | `got/d4_M16.rts --box=0.2,0.7,-0.05,0.55` | 00:35:12 | D 4 M 16; box 0.2..0.7 + (-0.05..0.55)i: 0; exit 0 |
| cnt5.log | `s2/s2_d8_M16.rts --box=0.05,1.4,-0.05,0.55` | 00:38:33 | D 8 M 16; no exit code (stopped or running) |
| d12b.log | `s2/s2_d12_M24.rts --beyn=0.52,0.25,0.32,0.5,64,24 --out=bey/a_s2_d12_M24.bin` | 04:41:09 | D 12 M 24; no exit code (stopped or running) |
| d12c.log | `s2/s2_d12_M32.rts --beyn=0.52,0.25,0.32,0.5,64,24 --out=bey/a_s2_d12_M32.bin` | 04:43:59 | D 12 M 32; no exit code (stopped or running) |
| d12e.log | `s2/s2_d12_M32.rts --beyn=0.52,0.25,0.32,0.5,64,24 --out=bey/a_s2_d12_M32.bin` | 04:54:18 | D 12 M 32; 64 points, 24 columns; exit 0 |
| d12e.log | `s2/s2_d12_M32.rts --vectors=bey/v_s2_d12_M32.bin --refine=2 --out=bey/r_s2_d12_M32.bin` | 05:07:10 | D 12 M 32; 2 vectors; exit 0 |
| d20_n.log | `box 0.1535,0.1595,-0.003,0.003` | 03:05:03 | D 8 M 24; box 0.1535..0.1595 + (-0.003..0.003)i: -2; no exit code (stopped or running) |
| d20_n.log | `box 0.292,0.298,-0.003,0.003` | 03:14:22 | D 8 M 24; box 0.292..0.298 + (-0.003..0.003)i: -2; no exit code (stopped or running) |
| d20_n.log | `D 20 M 16` | 03:25:07 | NOT SOLVED D 20 Delta 2.31511686289579402433942398 M 16; exit 1 |
| d20_n.log | `D 20 M 24` | 03:25:23 | NOT SOLVED D 20 Delta 2.31510314306825932381041954 M 24; exit 1 |
| d20_n.log | `D 20 M 32` | 03:25:33 | NOT SOLVED D 20 Delta 2.31510314266771769802015503 M 32; exit 1 |
| d8.log | `s2/s2_d8_M16.rts --beyn=0.7,0.25,0.9,0.55,72,48 --out=bey/a_s2_d8_M16.bin` | 01:34:52 | D 8 M 16; 72 points, 48 columns; exit 0 |
| d8.log | `s2/s2_d8_M16.rts --vectors=bey/v_s2_d8_M16.bin --refine=2 --out=bey/r_s2_d8_M16.bin` | 01:39:03 | D 8 M 16; exit 2 |
| d8.log | `s2/s2_d8_M24.rts --beyn=0.7,0.25,0.9,0.55,72,48 --out=bey/a_s2_d8_M24.bin` | 01:39:03 | D 8 M 24; no exit code (stopped or running) |
| d8b.log | `s2/s2_d8_M16.rts --vectors=bey/s_s2_d8_M16.bin --refine=6 --out=bey/t_s2_d8_M16.bin` | 01:39:59 | D 8 M 16; 3 vectors; exit 0 |
| d8b.log | `s2/s2_d8_M16.rts --box=0.32,2.5,-0.05,0.55` | 01:44:03 | D 8 M 16; box 0.32..2.5 + (-0.05..0.55)i: 1; exit 0 |
| d8b.log | `s2/s2_d8_M16.rts --beyn=1.35,0.25,1.1,0.6,64,24 --out=bey/a_s2_d8_M16.bin` | 02:00:35 | D 8 M 16; 64 points, 24 columns; exit 0 |
| d8c.log | `s2/s2_d8_M16.rts --vectors=bey/v_s2_d8_M16.bin --refine=3 --out=bey/r_s2_d8_M16.bin` | 02:04:37 | D 8 M 16; 5 vectors; exit 0 |
| d8c.log | `s2/s2_d8_M24.rts --vectors=bey/l_s2_d8_M24.bin --refine=3 --out=bey/r_s2_d8_M24.bin` | 02:07:06 | D 8 M 24; 5 vectors; exit 0 |
| d8c.log | `s2/s2_d8_M32.rts --vectors=bey/l_s2_d8_M32.bin --refine=3 --out=bey/r_s2_d8_M32.bin` | 02:12:49 | D 8 M 32; 5 vectors; exit 0 |
| d8c.log | `s2/s2_d8_M24.rts --box=0.325,2.5,-0.05,0.55` | 02:28:25 | D 8 M 24; no exit code (stopped or running) |
| d8d.log | `s2/s2_d8_M24.rts --scan=0.004,0.324,81` | 02:28:39 | D 8 M 24; 81 signs; exit 0 |
| d8d.log | `s2/s2_d8_M16.rts --beyn=0.18,0,0.17,0.14,48,20 --out=bey/b_s2_d8_M16.bin` | 02:39:15 | D 8 M 16; 48 points, 20 columns; exit 0 |
| d8d.log | `s2/s2_d8_M16.rts --beyn=0.18,0.25,0.17,0.14,48,20 --out=bey/b_s2_d8_M16.bin` | 02:41:38 | D 8 M 16; 48 points, 20 columns; exit 0 |
| d8d.log | `s2/s2_d8_M16.rts --beyn=0.18,0.5,0.17,0.14,48,20 --out=bey/b_s2_d8_M16.bin` | 02:43:58 | D 8 M 16; 48 points, 20 columns; exit 0 |
| d8d.log | `s2/s2_d8_M24.rts --beyn=0.18,0,0.17,0.14,48,20 --out=bey/b_s2_d8_M24.bin` | 02:46:19 | D 8 M 24; 48 points, 20 columns; exit 0 |
| d8d.log | `s2/s2_d8_M24.rts --beyn=0.18,0.25,0.17,0.14,48,20 --out=bey/b_s2_d8_M24.bin` | 02:52:33 | D 8 M 24; 48 points, 20 columns; exit 0 |
| d8d.log | `s2/s2_d8_M24.rts --beyn=0.18,0.5,0.17,0.14,48,20 --out=bey/b_s2_d8_M24.bin` | 02:59:19 | D 8 M 24; 48 points, 20 columns; exit 0 |
| jobs/10_d12scan.log | `s2/s2_d12_M32.rts --scan=0.3,0.85,45` | 05:09:36 | D 12 M 32; 45 signs; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M32.rts --beyn=0.31875,0,0.012,0.012,16,4 --out=bey/a_d12e1_M32.bin` | 05:18:45 | D 12 M 32; 16 points, 4 columns; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M32.rts --vectors=bey/v_d12e1_M32.bin --refine=2 --out=bey/r_d12e1_M32.bin` | 05:21:49 | D 12 M 32; 1 vectors; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M32.rts --beyn=0.46875,0,0.012,0.012,16,4 --out=bey/a_d12e2_M32.bin` | 05:23:04 | D 12 M 32; 16 points, 4 columns; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M32.rts --vectors=bey/v_d12e2_M32.bin --refine=2 --out=bey/r_d12e2_M32.bin` | 05:26:02 | D 12 M 32; 1 vectors; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M32.rts --beyn=0.64375,0,0.012,0.012,16,4 --out=bey/a_d12e3_M32.bin` | 05:27:15 | D 12 M 32; 16 points, 4 columns; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M32.rts --vectors=bey/v_d12e3_M32.bin --refine=2 --out=bey/r_d12e3_M32.bin` | 05:30:07 | D 12 M 32; 1 vectors; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M32.rts --beyn=0.8,0,0.016,0.012,16,5 --out=bey/a_d12e4_M32.bin` | 05:31:24 | D 12 M 32; 16 points, 5 columns; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M32.rts --vectors=bey/v_d12e4_M32.bin --refine=2 --out=bey/r_d12e4_M32.bin` | 05:34:30 | D 12 M 32; 2 vectors; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M48.rts --vectors=bey/l_d12e1_M48.bin --refine=2 --out=bey/r_d12e1_M48.bin` | 05:37:28 | D 12 M 48; 1 vectors; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M48.rts --vectors=bey/l_d12e2_M48.bin --refine=2 --out=bey/r_d12e2_M48.bin` | 05:42:12 | D 12 M 48; 1 vectors; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M48.rts --vectors=bey/l_d12e3_M48.bin --refine=2 --out=bey/r_d12e3_M48.bin` | 05:46:24 | D 12 M 48; 1 vectors; exit 0 |
| jobs/20_d12ell.log | `s2/s2_d12_M48.rts --vectors=bey/l_d12e4_M48.bin --refine=2 --out=bey/r_d12e4_M48.bin` | 05:50:20 | D 12 M 48; 2 vectors; exit 0 |
| jobs/40_g8.log | `s2/s2_d8_M32.rts --vectors=bey/l_g8.bin --refine=2 --out=bey/r_g8.bin` | 05:16:53 | D 8 M 32; 1 vectors; exit 0 |
| jobs/45_near0.log | `near0/e8_M64.rts --beyn=0.18,0,0.24,0.12,32,12 --out=bey/a_e8_M64.bin` | 05:58:34 | D 3.000078717 M 64; 32 points, 12 columns; exit 0 |
| jobs/80_d12box_M32.log | `s2/s2_d12_M32.rts --box=0.72,2.5,-0.05,0.55` | 09:29:50 | D 12 M 32; box 0.72..2.5 + (-0.05..0.55)i: 9; exit 1 |
| jobs/80_d12box_M32.log | `s2/s2_d12_M32.rts --box=0.256,0.72,-0.05,0.55` | 10:25:51 | D 12 M 32; box 0.256..0.72 + (-0.05..0.55)i: -4; exit 0 |
| jobs/80_d12box_M32.log | `s2/s2_d12_M32.rts --box=0.04,0.256,-0.05,0.55` | 10:50:42 | D 12 M 32; box 0.04..0.256 + (-0.05..0.55)i: 3; exit 0 |
| jobs/82_d12z.log | `s2/s2_d12_M32.rts --vectors=bey/r_s2_d12_M32.bin --refine=2 --out=bey/q_s2_d12_M32.bin` | 11:18:54 | D 12 M 32; 2 vectors; exit 0 |
| jobs/82_d12z.log | `s2/s2_d12_M48.rts --vectors=bey/l2_d12_M48.bin --refine=3 --out=bey/q_d12_M48.bin` | 11:20:31 | D 12 M 48; 2 vectors; exit 0 |
| jobs/84_d12box_M32fine.log | `s2/s2_d12_M32.rts --box=0.256,0.72,-0.05,0.55 --kt=60 --plan_tol=1e-38` | 11:34:34 | D 12 M 32; no exit code (stopped or running) |
| jobs/86_e5_96.log | `near0/e5_M96.rts --scan=-0.015,0.015,2` | 12:23:57 | D 3.000032744 M 96; 2 signs; exit 0 |
| jobs/88_d4_M24.log | `box/d4_M24.rts --box=1.1,2.5,-0.05,0.55` | 12:51:03 | D 4 M 24; box 1.1..2.5 + (-0.05..0.55)i: 0; exit 0 |
| jobs/88_d4_M24.log | `box/d4_M24.rts --box=0.05,1.1,-0.05,0.55` | 13:00:42 | D 4 M 24; box 0.05..1.1 + (-0.05..0.55)i: 2; exit 0 |
| jobs/90_d3003_M48.log | `box/solved_M48.rts --scan=-0.045,0.045,4 --plan_tol=1e-42` | 13:16:11 | D 3.003 M 48; 4 signs; exit 0 |
| jobs/90_d3003_M48.log | `box/solved_M48.rts --scan=0.7,0.7,1` | 13:19:27 | D 3.003 M 48; 1 signs; exit 0 |
| jobs/90_d3003_M48.log | `box/d4_M16.rts --scan=0.7,0.7,1 --kt=8 --plan_tol=1e-3` | 13:20:13 | D 4 M 16; 1 signs; exit 1 |
| jobs/90_d3003_M48.log | `box/d4_M16.rts --scan=0.7,0.7,1 --coarse=60,1e-38` | 13:20:13 | D 4 M 16; exit 1 |
| jobs/92_ring.log | `box/d4_M16.rts --beyn=0.18,0,0.24,0.12,32,0` | 13:28:25 | D 4 M 16; exit 0 |
| jobs/92_ring.log | `box/d4_M16.rts --beyn=0.55,0,0.5,0.2,32,0` | 13:29:32 | D 4 M 16; exit 0 |
| jobs/94_ring3003.log | `box/solved_M48.rts --beyn=1.275,0,1.225,0.25,64,0 --plan_tol=1e-42` | 13:41:56 | D 3.003 M 48; exit 0 |
| modes.log | `d4_M32` |  | D 4 M 32; no exit code (stopped or running) |
| pole_d4_M16.log | `got/d4_M16.rts --box=0.085,0.125,0.48,0.52 --trend=1` | 00:59:13 | D 4 M 16; box 0.085..0.125 + (0.48..0.52)i: -1; exit 0 |
| ref.log | `got/d4_M16.rts --vectors=bey/v_d4_M16.bin --refine=2 --out=bey/r_d4_M16.bin` | 01:17:39 | D 4 M 16; 9 vectors; exit 0 |
| ref.log | `got/d4_M24.rts --vectors=bey/v_d4_M24.bin --refine=2 --out=bey/r_d4_M24.bin` | 01:21:05 | D 4 M 24; 9 vectors; exit 0 |
| ref.log | `got/d4_M16.rts --box=1.1,2.5,-0.05,0.55` | 01:29:46 | D 4 M 16; box 1.1..2.5 + (-0.05..0.55)i: 0; exit 0 |
| ref.log | `got/d4_M24.rts --rates=0.17 --mutate=coef` | 01:33:24 | D 4 M 24; rate 0.1683575831797892; exit 0 |
