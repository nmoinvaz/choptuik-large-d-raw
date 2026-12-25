# I1328-modes-dh610: growing modes, solves and signs of the RT shooting solver, D 3 to 100

Machine: dh610-fedora (3 threads), 2026-12-24 to 25. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328.

Runs of `rtshoot newton`, `resid` and `modes` (solver/rt/shoot of the code repository). What follows from them is in
solver/rt/data/rt_values.csv, rt_modes.csv and rt_boxes.csv, and in notes/RT_FORMULATION.md section 17.

The programs were built from the branch wip/rt-check while the modes command was still the patch tests/modes_jac.patch;
src/modes.rs gives the same digits, contour files and Jacobians (compared at D 4, M 16).

- `sol/`: solved states, `_coef` and `_cone` with the mutated equations; `st/`, `hs/`, `hs2/`, `d20/`: starts, mapped from our
  solutions or cut to fewer points; `mv/`: states with moved nodes; `low/`: states at D 3.02 and 3.00621875.
- `near/`: states cut from a larger M at D 3.003 and 3.05. `near/s1_d3003_M48.rts` misses its equations by 1.4e-5; the solved
  states at D 3.003 are in I1328-modes-sprite3.
- `near0/`: D 3.0000787 (`e8`) and 3.0000327 (`e5`), cut from M 192.
- `bey/`: contour columns `a_*` (`--beyn`), the zeros' vectors `v_*`, `l_*` moved to a larger M, `r_*` and `q_*` refined.
- `box/`: the states whose stored boxes were formed again with the new plan (`jobs/60_boxes.log`, `70_d3003_M32.log`).
- `jobs/`: the queue of 2026-12-25; `done/` has the scripts that ran. `10_sign.log` and `12_sign96.log` hold the signs of det M near rate 0; `20_box3003.log` was
  stopped after a minute, since the same box runs on the solved state on sprite3.
- `*.sh`: the scripts as they ran. Paths are the machine's.

**The plan of the steps.** Until 11:40 UTC on 2026-12-25 `rtshoot modes` used the solver's plan of Taylor steps (order 40, 1e-30), which
is too coarse for det M at some states: the second solution at D 12 (M 32 and 48) and the solved state at D 3.003, M 48. The boxes
and scans of those states there must not be used (`jobs/50_d12high.log`, `52_scan3003.log`, `54_dense.log`, `55_d12A16.log`), and
`jobs/53_plan12.log` found the cause. Later runs use order 60 and 1e-38 and print the ratio to a coarser plan.

## Runs

Times are UTC. The command is the arguments of `rtshoot modes` unless it names another.

| log | command | start | result |
|---|---|---|---|
| bey/q_s1_d3003_M48.log | `near/s1_d3003_M48.rts --vectors=bey/v_s1_d3003_M48.bin --refine=2 --out=bey/q_s1_d3003_M48.bin` | 06:16:37 | D 3.003 M 48; 4 vectors; exit 0 |
| bey/r_s1_d3003_M32.log | `near/s1_d3003_M32.rts --vectors=bey/v_s1_d3003_M32.bin --refine=2 --out=bey/r_s1_d3003_M32.bin` | 02:08:31 | D 3.003 M 32; 8 vectors; exit 0 |
| bey/r_s1_d3003_M48.log | `near/s1_d3003_M48.rts --vectors=bey/l_s1_d3003_M48.bin --refine=2 --out=bey/r_s1_d3003_M48.bin` | 02:33:15 | D 3.003 M 48; 8 vectors; exit 0 |
| bey/v_s1_d3003_M32.log | `near/s1_d3003_M32.rts --vectors=bey/v_s1_d3003_M32.bin` | 01:56:36 | D 3.003 M 32; exit 0 |
| big2.log | `sol/moved_D3.05_M64.rts --rates=1.211 --poly=10 --span=1.18,1.24 --time=1` | 00:40:27 | D 3.05 M 64; exit 2 |
| big2.log | `low/D3.02_M96.rts --rates=1.35628 --poly=9 --span=1.34,1.37 --time=1` | 00:50:49 | D 3.02 M 96; no exit code (stopped or running) |
| big3.log | `sol/moved_D3.05_M64.rts --rates=1.211 --poly=10 --span=1.18,1.24` | 01:02:31 | D 3.05 M 64; rate 1.2112169962080857; exit 0 |
| big3.log | `low/D3.02_M96.rts --rates=1.35628 --poly=9 --span=1.34,1.37` | 01:15:35 | D 3.02 M 96; no exit code (stopped or running) |
| big3_part.log | `sol/moved_D3.05_M64.rts --rates=1.211 --poly=10 --span=1.18,1.24` | 01:02:31 | D 3.05 M 64; rate 1.2112169962080857; exit 0 |
| big3_part.log | `low/D3.02_M96.rts --rates=1.35628 --poly=9 --span=1.34,1.37` | 01:15:35 | D 3.02 M 96; no exit code (stopped or running) |
| d12m.log | `d20/n_D12_M32.rts` | 03:37:26 | SOLVED D 12 Delta 2.90255922803253403565447180 M 32; exit 0 |
| d12m.log | `d20/n_D12_M48.rts` | 03:39:25 | SOLVED D 12 Delta 2.90255922803253404312056387 M 48; exit 0 |
| d12m.log | `d20/n_D16_M32.rts` | 03:46:20 | NOT SOLVED D 16 Delta 2.52788126352899070508298817 M 32; exit 1 |
| d12m.log | `d20/n_D16_M48.rts` | 03:46:51 | no exit code (stopped or running) |
| d20m.log | `d20/n_M32_09.rts` | 03:27:58 | NOT SOLVED D 20 Delta 2.31510314256785399219096882 M 32; exit 1 |
| d20m.log | `d20/n_M48_09.rts` | 03:30:13 | NOT SOLVED D 20 Delta 2.31510314266769833319536174 M 48; exit 1 |
| d20m.log | `d20/n_M32_0808509095.rts` | 03:31:42 | NOT SOLVED D 20 Delta 2.31510314260948587073191512 M 32; exit 1 |
| d20m.log | `d20/n_M48_0808509095.rts` | 03:33:13 | NOT SOLVED D 20 Delta 2.31510314266769527021761901 M 48; exit 1 |
| hid.log | `resid d20_M32` |  | no exit code (stopped or running) |
| hid.log | `d20_M32: d20_M32.rts` | 22:59:44 | SOLVED D 20.043653 Delta 2.11114029261447952597607533 M 32; exit 0 |
| hid.log | `resid d30_M32` |  | no exit code (stopped or running) |
| hid.log | `d30_M32: d30_M32.rts` | 23:00:44 | NOT SOLVED D 30.068824 Delta 1.96426787625966762043398227 M 32; exit 1 |
| hid.log | `resid d40_M32` |  | no exit code (stopped or running) |
| hid.log | `d40_M32: d40_M32.rts` | 23:00:57 | NOT SOLVED D 40.020065 Delta 1.88845166449061383795288073 M 32; exit 1 |
| hid.log | `resid d100_M32` |  | no exit code (stopped or running) |
| hid.log | `d100_M32: d100_M32.rts` | 23:01:09 | NOT SOLVED D 100.11836498081966 Delta 1.74490929887941550969850391 M 32; exit 1 |
| hid.log | `d20_M32_ks160: d20_M32.rts --ks=160` | 23:01:23 | SOLVED D 20.043653 Delta 2.11114029261447952597607833 M 32; exit 0 |
| hid.log | `d40_M32_ks160: d40_M32.rts --ks=160` | 23:03:05 | NOT SOLVED D 40.020065 Delta 1.88845166449061383795288073 M 32; exit 1 |
| hid.log | `d100_M32_ks160: d100_M32.rts --ks=160` | 23:03:24 | NOT SOLVED D 100.11836498081966 Delta 1.74490929887941550969850391 M 32; exit 1 |
| hid.log | `resid d100n_M32` |  | no exit code (stopped or running) |
| hid.log | `d100n_M32: d100n_M32.rts` | 23:03:45 | NOT SOLVED D 100.11836498081966 Delta 1.74490929887941550969850391 M 32; exit 1 |
| hid.log | `d100n_M32_ks160: d100n_M32.rts --ks=160` | 23:04:02 | NOT SOLVED D 100.11836498081966 Delta 1.74490929887941550969850391 M 32; exit 1 |
| hid.log | `d20_M48: d20_M48.rts` | 23:04:26 | no exit code (stopped or running) |
| hid2.log | `d20n_M16: d20n_M16.rts` | 23:07:31 | NOT SOLVED D 20.043653 Delta 2.11114040625056483037256503 M 16; exit 1 |
| hid2.log | `d30n_M16: d30n_M16.rts` | 23:07:44 | NOT SOLVED D 30.068824 Delta 1.96426769647200176178687244 M 16; exit 1 |
| hid2.log | `d40n_M16: d40n_M16.rts` | 23:08:03 | NOT SOLVED D 40.020065 Delta 1.88845161632590688986338064 M 16; exit 1 |
| hid2.log | `d20n_M24: d20n_M24.rts` | 23:08:39 | NOT SOLVED D 20.043653 Delta 2.11114029261448118758829726 M 24; exit 1 |
| hid2.log | `d30n_M24: d30n_M24.rts` | 23:09:11 | NOT SOLVED D 30.068824 Delta 1.96426787671931464017948817 M 24; exit 1 |
| hid2.log | `d40n_M24: d40n_M24.rts` | 23:09:41 | NOT SOLVED D 40.020065 Delta 1.88845166449061372917189817 M 24; exit 1 |
| hid2.log | `d20n_M32: d20n_M32.rts` | 23:09:54 | NOT SOLVED D 20.043653 Delta 2.11114029261447956827247669 M 32; exit 1 |
| hid2.log | `d30n_M32: d30n_M32.rts` | 23:11:40 | NOT SOLVED D 30.068824 Delta 1.96426787625966762043398227 M 32; exit 1 |
| hid2.log | `d40n_M32: d40n_M32.rts` | 23:11:53 | NOT SOLVED D 40.020065 Delta 1.88845166449061383632602383 M 32; exit 1 |
| hid2.log | `d100n_M16: d100n_M16.rts` | 23:12:20 | NOT SOLVED D 100.11836498081966 Delta 1.74490929773978339950770459 M 16; exit 1 |
| hid2.log | `d100n_M24: d100n_M24.rts` | 23:12:27 | NOT SOLVED D 100.11836498081966 Delta 1.74490929887948173575678026 M 24; exit 1 |
| jobs/10_sign.log | `near/s1_d3003_M48.rts --scan=-0.045,0.045,4` | 06:52:59 | D 3.003 M 48; 4 signs; exit 0 |
| jobs/10_sign.log | `near0/e8_M64.rts --scan=-0.045,0.045,4` | 07:00:24 | D 3.000078717 M 64; 4 signs; exit 0 |
| jobs/10_sign.log | `near0/e5_M64.rts --scan=-0.045,0.045,4` | 07:23:46 | D 3.000032744 M 64; 4 signs; exit 0 |
| jobs/10_sign.log | `near0/e8_M96.rts --scan=-0.045,0.045,4` | 07:47:41 | no exit code (stopped or running) |
| jobs/12_sign96.log | `near0/e8_M96.rts --scan=-0.015,0.015,2` | 07:47:42 | D 3.000078717 M 96; 2 signs; exit 0 |
| jobs/12_sign96.log | `near0/e5_M96.rts --scan=-0.015,0.015,2` | 08:22:00 | D 3.000032744 M 96; 2 signs; exit 0 |
| jobs/20_box3003.log | `near/s1_d3003_M48.rts --box=0.05,2.5,-0.02,0.52` | 08:56:04 | D 3.003 M 48; exit 143 |
| jobs/30_gamma.log | `low/D3.02_M96.rts --rates=1.35628 --poly=9 --span=1.34,1.37` | 08:57:24 | D 3.02 M 96; rate 1.3562794689832331; exit 0 |
| jobs/30_gamma.log | `low/D3.02_M64.rts --rates=1.35628 --poly=10 --span=1.34,1.37` | 09:30:06 | D 3.02 M 64; rate 1.3562794689832331; exit 0 |
| jobs/30_gamma.log | `low/D3.00621875_M96.rts --rates=1.5394 --poly=9 --span=1.525,1.555` | 09:39:57 | D 3.00621875 M 96; rate 1.5394096017370604; exit 0 |
| jobs/30_gamma.log | `sol/moved_D3.05_M96.rts --rates=1.211 --poly=9 --span=1.195,1.225` | 10:07:23 | D 3.05 M 96; rate 1.2112169962080857; exit 0 |
| jobs/30_gamma.log | `quad, finer plan` | 10:31:09 | SOLVED D 4 Delta 3.44545240222782134997151195 M 64; exit 0 |
| jobs/50_d12high.log | `s2/s2_d12_M32.rts --scan=0.85,2.5,34` | 10:38:34 | D 12 M 32; 34 signs; exit 0 |
| jobs/50_d12high.log | `s2/s2_d12_M32.rts --scan=1.9,2.1,3 --lu=dense` | 10:42:50 | D 12 M 32; 3 signs; exit 0 |
| jobs/50_d12high.log | `s2/s2_d12_M32.rts --scan=1.9,2.1,3` | 10:43:18 | D 12 M 32; 3 signs; exit 0 |
| jobs/50_d12high.log | `s2/s2_d12_M48.rts --scan=0.85,2.5,34` | 10:43:54 | D 12 M 48; 34 signs; exit 0 |
| jobs/52_scan3003.log | `near/solved_d3003_M48.rts --scan=1.7,2.5,17` | 11:00:49 | D 3.003 M 48; 17 signs; exit 0 |
| jobs/53_plan12.log | `s2/s2_d12_M48.rts --scan=0.95,1.15,5` | 11:09:31 | D 12 M 48; 5 signs; exit 0 |
| jobs/53_plan12.log | `s2/s2_d12_M48.rts --scan=0.95,1.15,5 --kt=60 --plan_tol=1e-36` | 11:12:14 | D 12 M 48; 5 signs; exit 0 |
| jobs/53_plan12.log | `s2/s2_d12_M48.rts --scan=0.95,1.15,5 --ks=160` | 11:15:43 | D 12 M 48; 5 signs; exit 0 |
| jobs/53_plan12.log | `s2/s2_d12_M48.rts --scan=0.95,1.15,5 --kc=120` | 11:18:55 | D 12 M 48; 5 signs; exit 0 |
| jobs/53_plan12.log | `s2/s2_d12_M32.rts --scan=2.3,2.5,5 --kt=60 --plan_tol=1e-36` | 11:21:23 | D 12 M 32; 5 signs; exit 0 |
| jobs/53_plan12.log | `s2/s2_d12_M32.rts --scan=2.3,2.5,5 --ks=160` | 11:22:38 | D 12 M 32; 5 signs; exit 0 |
| jobs/53_plan12.log | `s2/s2_d12_M32.rts --scan=2.3,2.5,5 --kc=120` | 11:24:09 | D 12 M 32; 5 signs; exit 0 |
| jobs/54_dense.log | `s2/s2_d12_M48.rts --scan=1,1.1,3 --lu=dense` | 11:24:43 | D 12 M 48; 3 signs; exit 0 |
| jobs/54_dense.log | `s2/s2_d12_M32.rts --scan=2.4,2.5,3 --lu=dense` | 11:25:50 | D 12 M 32; 3 signs; exit 0 |
| jobs/55_d12A16.log | `s2/s2_d12_M32.rts --box=0.72,1.6,-0.05,0.55` | 11:26:17 | D 12 M 32; no exit code (stopped or running) |
| jobs/56_d12A.log | `s2/s2_d12_M32.rts --box=0.72,2.5,-0.05,0.55 --kt=60 --plan_tol=1e-38` | 11:34:28 | D 12 M 32; no exit code (stopped or running) |
| jobs/60_boxes.log | `box/d4_M16.rts --box=0.05,1.1,-0.05,0.55` | 12:05:51 | D 4 M 16; box 0.05..1.1 + (-0.05..0.55)i: 2; exit 0 |
| jobs/60_boxes.log | `box/d4_M16.rts --box=0.085,0.125,0.48,0.52` | 12:12:50 | D 4 M 16; box 0.085..0.125 + (0.48..0.52)i: -1; exit 0 |
| jobs/60_boxes.log | `box/d4_M16.rts --box=0.2,0.7,-0.05,0.55` | 12:15:44 | D 4 M 16; box 0.2..0.7 + (-0.05..0.55)i: 0; exit 0 |
| jobs/60_boxes.log | `box/d4_M16.rts --box=1.1,2.5,-0.05,0.55` | 12:18:43 | D 4 M 16; box 1.1..2.5 + (-0.05..0.55)i: 0; exit 0 |
| jobs/60_boxes.log | `box/s2_d8_M16.rts --box=0.32,2.5,-0.05,0.55` | 12:21:20 | D 8 M 16; box 0.32..2.5 + (-0.05..0.55)i: 1; exit 0 |
| jobs/70_d3003_M32.log | `box/s1_d3003_M32.rts --box=0.05,2.5,-0.02,0.52` | 13:00:12 | D 3.003 M 32; box 0.05..2.5 + (-0.02..0.52)i: 5; exit 0 |
| mv.log | `moved_D3.05_M64` | 00:12:21 | SOLVED D 3.05 Delta 2.48492716378791258222498175 M 64; exit 0 |
| mv.log | `moved_D3.05_M96` | 00:13:35 | SOLVED D 3.05 Delta 2.48492716378791258222281157 M 96; exit 0 |
| mv.log | `quad, finer plan` | 00:30:45 | no exit code (stopped or running) |
| near3.log | `near/s1_d3003_M32.rts --beyn=1.15,0.25,1.4,0.55,84,40 --out=bey/a_s1_d3003_M32.bin` | 01:18:16 | D 3.003 M 32; 84 points, 40 columns; exit 0 |
| near3.log | `near/s1_d3003_M32.rts --vectors=bey/v_s1_d3003_M32.bin` | 01:56:36 | D 3.003 M 32; exit 0 |
| near3.log | `near/s1_d305_M32.rts --beyn=1.15,0.25,1.4,0.55,84,40 --out=bey/a_s1_d305_M32.bin` | 02:00:28 | D 3.05 M 32; no exit code (stopped or running) |
| near3_part.log | `near/s1_d3003_M32.rts --beyn=1.15,0.25,1.4,0.55,84,40 --out=bey/a_s1_d3003_M32.bin` | 01:18:16 | D 3.003 M 32; 84 points, 40 columns; exit 0 |
| near3_part.log | `near/s1_d3003_M32.rts --vectors=bey/v_s1_d3003_M32.bin` | 01:56:36 | D 3.003 M 32; exit 0 |
| near3_part.log | `near/s1_d305_M32.rts --beyn=1.15,0.25,1.4,0.55,84,40 --out=bey/a_s1_d305_M32.bin` | 02:00:28 | D 3.05 M 32; no exit code (stopped or running) |
| near4.log | `near/s1_d3003_M32.rts --vectors=bey/v_s1_d3003_M32.bin --refine=2 --out=bey/r_s1_d3003_M32.bin` | 02:08:31 | D 3.003 M 32; 8 vectors; exit 0 |
| near4.log | `near/s1_d3003_M48.rts --vectors=bey/l_s1_d3003_M48.bin --refine=2 --out=bey/r_s1_d3003_M48.bin` | 02:33:15 | D 3.003 M 48; 8 vectors; exit 0 |
| near4.log | `near/s1_d3003_M32.rts --box=0.05,2.5,-0.02,0.52` | 03:25:46 | D 3.003 M 32; box 0.05..2.5 + (-0.02..0.52)i: 5; exit 0 |
| near4.log | `near/s1_d305_M32.rts --beyn=1.15,0.25,1.4,0.55,84,40 --out=bey/a_s1_d305_M32.bin` | 04:45:51 | D 3.05 M 32; no exit code (stopped or running) |
| near5.log | `near/s1_d3003_M48.rts --beyn=1.4,0.25,1.2,0.55,64,16 --out=bey/a_s1_d3003_M48.bin` | 04:45:51 | D 3.003 M 48; 64 points, 16 columns; exit 0 |
| near5.log | `near/s1_d3003_M48.rts --vectors=bey/v_s1_d3003_M48.bin --refine=2 --out=bey/q_s1_d3003_M48.bin` | 06:16:37 | D 3.003 M 48; 4 vectors; exit 0 |
| near5.log | `near/s1_d3003_M48.rts --box=0.05,2.5,-0.02,0.52` | 06:52:58 | D 3.003 M 48; no exit code (stopped or running) |
| s2m2.log | `s2/s2_d8_M32.rts --scan=0.05,1.25,25` | 00:01:43 | D 8 M 32; 25 signs; exit 0 |
| s2m2.log | `s2/s2_d8_M32.rts --box=0.05,1.25,-0.25,0.75` | 00:11:03 | D 8 M 32; no exit code (stopped or running) |
| vals.log | `d4_M32: d4_M32.rts` | 22:45:16 | SOLVED D 4 Delta 3.44545240222782124653388040 M 32; exit 0 |
| vals.log | `d4_M32_coef: d4_M32.rts --mutate=coef` | 22:45:35 | SOLVED D 4 Delta 3.44276340678089010765050757 M 32; exit 0 |
| vals.log | `d4_M32_cone: d4_M32.rts --mutate=cone` | 22:46:12 | SOLVED D 4 Delta 3.39025480929299945998823198 M 32; exit 0 |
| vals.log | `d10_M32: d10_M32.rts` | 22:47:04 | SOLVED D 10 Delta 2.52107891956194448317050566 M 32; exit 0 |
| vals.log | `d10_M32_coef: d10_M32.rts --mutate=coef` | 22:47:23 | SOLVED D 10 Delta 2.52313908059737682224683591 M 32; exit 0 |
| vals.log | `d10_M32_cone: d10_M32.rts --mutate=cone` | 22:48:32 | NOT SOLVED D 10 Delta 2.52107891956086237068699410 M 32; exit 1 |
| vals.log | `d4_M48: d4_M48.rts` | 22:48:37 | SOLVED D 4 Delta 3.44545240222782134997151187 M 48; exit 0 |
| vals.log | `d4_M64: d4_M64.rts` | 22:49:07 | SOLVED D 4 Delta 3.44545240222782134997151195 M 64; exit 0 |
| vals.log | `d20.04_M32: d20.04_M32.rts` | 22:50:21 | NOT SOLVED D 20.043653 Delta 2.11208015471759715212759799 M 32; exit 1 |
| vals.log | `d6_M32: d6_M32.rts` | 22:50:26 | SOLVED D 6 Delta 3.00948322049297423156123029 M 32; exit 0 |
| vals.log | `d6_M48: d6_M48.rts` | 22:50:38 | SOLVED D 6 Delta 3.00948322049297423149619450 M 48; exit 0 |
| vals.log | `d10_M16: d10_M16.rts` | 22:51:11 | SOLVED D 10 Delta 2.52107891956576447814599948 M 16; exit 0 |
| vals.log | `d10_M24: d10_M24.rts` | 22:51:14 | SOLVED D 10 Delta 2.52107891956194448331205440 M 24; exit 0 |
| vals.log | `d10_M48: d10_M48.rts` | 22:51:22 | SOLVED D 10 Delta 2.52107891956194448317050565 M 48; exit 0 |
| vals.log | `d20.04_M16: d20.04_M16.rts` | 22:51:54 | NOT SOLVED D 20.043653 Delta 2.11208015470742706166726857 M 16; exit 1 |
| vals.log | `d20.04_M24: d20.04_M24.rts` | 22:51:55 | NOT SOLVED D 20.043653 Delta 2.11208015471759716393548613 M 24; exit 1 |
| vals.log | `d20.04_M48: d20.04_M48.rts` | 22:51:59 | no exit code (stopped or running) |
| vals2.log | `d4_M48_coef: d4_M48.rts --mutate=coef` | 22:52:02 | SOLVED D 4 Delta 3.44276340678089021164213071 M 48; exit 0 |
| vals2.log | `d4_M48_cone: d4_M48.rts --mutate=cone` | 22:52:50 | SOLVED D 4 Delta 3.39025480929300000000000000 M 48; exit 0 |
| vals2.log | `d10_M48: d10_M48.rts` | 22:55:01 | SOLVED D 10 Delta 2.52107891956194448317050565 M 48; exit 0 |
| vals2.log | `d10_M48_coef: d10_M48.rts --mutate=coef` | 22:56:12 | no exit code (stopped or running) |
| vals3.log | `d10_M48_coef: d10_M48.rts --mutate=coef` | 23:12:46 | SOLVED D 10 Delta 2.52313908059737682224683590 M 48; exit 0 |
| vals3.log | `quad` |  | no exit code (stopped or running) |
| vals3.log | `d4q_M64: ../sol/d4_M64.rts --prec=q` | 23:16:53 | SOLVED D 4 Delta 3.44545240222782134997151195 M 64; exit 0 |
| vals3.log | `d6_M48: d6_M48.rts` | 23:31:37 | SOLVED D 6 Delta 3.00948322049297423149619450 M 48; exit 0 |
| vals3.log | `d10_M16: d10_M16.rts` | 23:32:42 | SOLVED D 10 Delta 2.52107891956576447814599948 M 16; exit 0 |
| vals3.log | `d10_M24: d10_M24.rts` | 23:32:47 | SOLVED D 10 Delta 2.52107891956194448331205440 M 24; exit 0 |
| vals3.log | `d6_M24: d6_M24.rts` | 23:32:58 | SOLVED D 6 Delta 3.00948322049301929973799953 M 24; exit 0 |
| vals3.log | `d4_M40: d4_M40.rts` | 23:33:09 | SOLVED D 4 Delta 3.44545240222782134996868190 M 40; exit 0 |
| vals3.log | `d4_M48_kt30: d4_M48.rts --kt=30` | 23:33:45 | SOLVED D 4 Delta 3.44545240222782134997151187 M 48; exit 0 |
| vals3.log | `d4_M48_kt50: d4_M48.rts --kt=50` | 23:35:00 | SOLVED D 4 Delta 3.44545240222782134997151187 M 48; exit 0 |
| vals3.log | `d4_M48_kc60: d4_M48.rts --kc=60` | 23:36:06 | SOLVED D 4 Delta 3.44545240222782134997151187 M 48; exit 0 |
| vals3.log | `d4_M48_kc120: d4_M48.rts --kc=120` | 23:37:08 | SOLVED D 4 Delta 3.44545240222782134997151187 M 48; exit 0 |
| vals3.log | `d4_M48_ks60: d4_M48.rts --ks=60` | 23:38:17 | SOLVED D 4 Delta 3.44545240222782134997151187 M 48; exit 0 |
| vals3.log | `d4_M48_ks120: d4_M48.rts --ks=120` | 23:39:12 | SOLVED D 4 Delta 3.44545240222782134997151187 M 48; exit 0 |
| vals3.log | `d4_M48_n16: d4_M48_n16.rts` | 23:40:25 | SOLVED D 4 Delta 3.44545240222782134997151187 M 48; exit 0 |
| vals3.log | `d4_M48_n5: d4_M48_n5.rts --kc=120 --ks=120` | 23:42:05 | SOLVED D 4 Delta 3.44545240222782134997151187 M 48; exit 0 |
| vals3.log | `d6_M64: d6_M64.rts` | 23:43:19 | SOLVED D 6 Delta 3.00948322049297423149619450 M 64; exit 0 |

## Left out

Over 90 MB: `bey/a_s1_d3003_M32.bin` (108 MB). The log beside it holds what was read from it.
