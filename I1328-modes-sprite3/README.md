# I1328-modes-sprite3: zeros, boxes and contours of the RT mode matrix at D 3.00003 to 12

Machine: choptuik-sprite3 (8 virtual cores), 2026-12-25. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328.

Runs of `rtshoot modes` built from src/modes.rs (solver/rt/shoot of the code repository, branch wip/rt-check) with
`cargo build --profile quick --features all-sizes`. What follows from them is in solver/rt/data/rt_modes.csv and rt_boxes.csv, and in
notes/RT_FORMULATION.md section 17.5.

- `d3003/`: the first solution at D 3.003 solved at M 48 and 64 (`solved_*`) from the stored M 96 state (`s3003_M96.rts`), and
  the rate of its growing mode at the three M: `rates3003.log`, and `more3003.log`, which has the other zeros and the box too.
- `q/`: a queue, one script and log per job in `q/jobs/`: the contour and refined zeros near rate 0 at D 3.0000787 (`e8`) and
  3.0000327 (`e5`), and the second solution's boxes at D 12.
- `cmp/`: the same eight runs at D 4 with the old patched build (`_old`) and with src/modes.rs (`_new`), and their bytes compared.
- `plan/`: 2026-12-25 from 11:15 UTC. `plan.log`, `sign2.log`, `sign3.log`: ln|det M| at the same rates with several plans of the steps.
  `seq.log`, `tail.log`: the two controls at D 12, M 48, the signs again with the new plan, and the growing rate at D 3.003, M 64 with both
  plans (`r64_30.bin`, `r64_38.bin`). `b24.log`, `c51.log`, `ell.log`: boxes at M 24 and at D 3.003, M 48, and the contour at D 3.0000787.
  `r12.log`: det M on circles about the zero 0.7965 at D 12, M 32; `rt_shoot_modes.py ring` counts 1 and 2 on them.
  `box3.log`, `c48.log`, `c49.log`, `c50.log`: stopped, or refused for too few points of `--poly`.
- `dbg.log`, `dbg2.log`: the stack overflow of a debug build before and after rayon's threads got 64 MB.
- `*.rts` and their `*.log` at the top: first solution, D 3.0475 to 8, states mapped from our own solutions (`rt_shoot_map.py`), with
  the map's checks in the log. They are starts, and some miss the map's bar of 1e-6 at their M. `g48.*` and `g64.*` are cut to M 48 and 64.
- `forecast.txt`: what was expected of each run, with the time it was written.

**The plan of the steps.** Until 11:40 UTC on 2026-12-25 `rtshoot modes` used the solver's plan of Taylor steps (order 40, 1e-30), which
is too coarse for det M at some states: the second solution at D 12 (M 32 and 48) and the solved state at D 3.003, M 48. The boxes
and scans of those states there must not be used (`q/jobs/30_d12box_M48.log`; the box in
`d3003/more3003.log` was stopped). Later runs use order 60 and 1e-38 and print the ratio to a coarser plan.

## Runs

Times are UTC. The command is the arguments of `rtshoot modes` unless it names another.

| log | command | start | result |
|---|---|---|---|
| d3003/more3003.log | `M 96` | 08:57:08 | D 3.003 M 96; 1 vectors; exit 0 |
| d3003/more3003.log | `M 48 others` | 09:01:27 | D 3.003 M 48; 6 vectors; exit 0 |
| d3003/more3003.log | `M 48 box` | 09:17:26 | D 3.003 M 48; no exit code (stopped or running) |
| d3003/rates3003.log | `M 48 products` | 08:51:40 | D 3.003 M 48; 1 vectors; exit 0 |
| d3003/rates3003.log | `M 64 products` | 08:51:40 | D 3.003 M 64; 1 vectors; exit 0 |
| d3003/rates3003.log | `M 48 refine` | 08:51:41 | D 3.003 M 48; 1 vectors; exit 0 |
| d3003/rates3003.log | `M 64 refine` | 08:52:42 | D 3.003 M 64; 1 vectors; exit 0 |
| d3003/solve3003.log | `M 48` | 08:45:35 | SOLVED D 3.003 Delta 1.94106498880946325931721925 M 48; no exit code (stopped or running) |
| d3003/solve3003.log | `M 64` | 08:46:09 | SOLVED D 3.003 Delta 1.94106498847475088024749143 M 64; no exit code (stopped or running) |
| dbg.log | `x86 before, RUST_MIN_STACK ''` |  | D 4 M 32; exit 134 |
| dbg.log | `x86 before, RUST_MIN_STACK '1048576'` |  | exit 134 |
| dbg.log | `x86 before, RUST_MIN_STACK '4194304'` |  | D 4 M 32; exit 134 |
| plan/b24.log | `s2_d8_M24.rts --box=0.1535,0.1595,-0.003,0.003` | 12:06:50 | D 8 M 24; box 0.1535..0.1595 + (-0.003..0.003)i: -2; exit 0 |
| plan/b24.log | `s2_d8_M24.rts --box=0.2031,0.2091,0.497,0.503` | 12:16:06 | D 8 M 24; box 0.2031..0.2091 + (0.497..0.503)i: -1; exit 0 |
| plan/b24.log | `s2_d8_M24.rts --box=0.292,0.298,-0.003,0.003` | 12:22:58 | D 8 M 24; box 0.292..0.298 + (-0.003..0.003)i: -2; exit 0 |
| plan/b24.log | `s2_d8_M24.rts --box=0.04,2.5,-0.05,0.55` | 12:38:45 | D 8 M 24; box 0.04..2.5 + (-0.05..0.55)i: -4; exit 0 |
| plan/b24.log | `d4_M24.rts --box=0.05,1.1,-0.05,0.55` | 13:10:54 | D 4 M 24; no exit code (stopped or running) |
| plan/box3.log | `../plan/solved_M48.rts --box=0.05,2.5,-0.02,0.52 --kt=60 --plan_tol=1e-38` | 11:34:30 | D 3.003 M 48; no exit code (stopped or running) |
| plan/c48.log | `s1_d3003_M32.rts --box=0.05,2.5,-0.02,0.52 --poly=40 --span=0.05,2.5` | 12:18:06 | D 3.003 M 32; exit 2 |
| plan/c48.log | `solved_M48.rts --box=0.05,2.5,-0.02,0.52 --poly=40 --span=0.05,2.5` | 12:27:41 | D 3.003 M 48; no exit code (stopped or running) |
| plan/c49.log | `solved_M48.rts --box=0.05,2.5,-0.02,0.52 --poly=40 --span=0.05,2.5 --plan_tol=1e-42` | 12:29:31 | D 3.003 M 48; no exit code (stopped or running) |
| plan/c50.log | `s1_d3003_M32.rts --box=0.05,2.5,-0.02,0.52 --poly=66 --span=0.05,2.5` | 12:32:00 | D 3.003 M 32; exit 2 |
| plan/c50.log | `solved_M48.rts --box=0.05,2.5,-0.02,0.52 --poly=66 --span=0.05,2.5 --plan_tol=1e-42` | 12:42:03 | D 3.003 M 48; no exit code (stopped or running) |
| plan/c51.log | `solved_M48.rts --box=0.05,2.5,-0.02,0.52 --plan_tol=1e-42` | 12:45:00 | D 3.003 M 48; box 0.05..2.5 + (-0.02..0.52)i: 5; exit 0 |
| plan/c51.log | `solved_M48.rts --scan=-0.045,0.045,4 --plan_tol=1e-42` | 15:55:17 | D 3.003 M 48; no exit code (stopped or running) |
| plan/ell.log | `../q/e8_M64.rts --beyn=0.18,0,0.24,0.12,32,0` | 13:00:36 | D 3.000078717 M 64; exit 0 |
| plan/ell.log | `../q/e8_M64.rts --scan=0.015,0.015,1 --coarse=60,1e-38` | 14:21:30 | D 3.000078717 M 64; exit 1 |
| plan/plan.log | `d4_M16.rts 0.3,2.4,4` | 11:22:06 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `d4_M16.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-34` | 11:22:08 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `d4_M16.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-38` | 11:22:10 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `d4_M24.rts 0.3,2.4,4` | 11:22:12 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `d4_M24.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-34` | 11:22:16 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `d4_M24.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-38` | 11:22:20 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d8_M16.rts 0.3,2.4,4` | 11:22:24 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d8_M16.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-34` | 11:22:26 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d8_M16.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-38` | 11:22:28 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d8_M24.rts 0.3,2.4,4` | 11:22:30 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d8_M24.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-34` | 11:22:34 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d8_M24.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-38` | 11:22:39 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d12_M32.rts 0.3,2.4,4` | 11:22:45 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d12_M32.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-34` | 11:22:51 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d12_M32.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-38` | 11:22:59 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s1_d3003_M32.rts 0.3,2.4,4` | 11:23:08 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s1_d3003_M32.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-34` | 11:23:20 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s1_d3003_M32.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-38` | 11:23:34 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `solved_M48.rts 0.3,2.4,4` | 11:23:50 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `solved_M48.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-34` | 11:24:12 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `solved_M48.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-38` | 11:24:37 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d12_M48.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-34` | 11:25:07 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d12_M48.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-38` | 11:25:30 | 4 signs; no exit code (stopped or running) |
| plan/plan.log | `s2_d12_M48.rts 0.3,2.4,4 --kt=80 --plan_tol=1e-42` | 11:25:57 | 4 signs; no exit code (stopped or running) |
| plan/r12.log | `../q/s2_d12_M32.rts --beyn=0.7964690318650458,0,0.008,0.008,16,0` | 13:51:02 | D 12 M 32; exit 0 |
| plan/r12.log | `../q/s2_d12_M32.rts --beyn=0.7964690318650458,0,0.05,0.05,16,0` | 13:54:04 | D 12 M 32; exit 0 |
| plan/r12.log | `../q/s2_d12_M32.rts --beyn=0.7964690318650458,0,0.008,0.008,16,0 --kt=40 --plan_tol=1e-30` | 13:56:53 | D 12 M 32; exit 1 |
| plan/seq.log | `s2_d12_M48.rts --scan=0.95,1.15,3 --kt=40 --plan_tol=1e-30` | 11:57:18 | D 12 M 48; 3 signs; exit 1 |
| plan/seq.log | `s2_d12_M48.rts --scan=0.95,1.15,3` | 11:57:38 | D 12 M 48; 3 signs; exit 0 |
| plan/seq.log | `e8_M64.rts --scan=-0.045,0.045,4` | 11:58:08 | D 3.000078717 M 64; 4 signs; exit 0 |
| plan/seq.log | `e5_M64.rts --scan=-0.045,0.045,4` | 12:03:35 | D 3.000032744 M 64; 4 signs; exit 0 |
| plan/seq.log | `e8_M96.rts --scan=-0.015,0.015,2` | 12:14:43 | D 3.000078717 M 96; 2 signs; exit 0 |
| plan/seq.log | `e5_M96.rts --scan=-0.015,0.015,2` | 12:37:06 | D 3.000032744 M 96; no exit code (stopped or running) |
| plan/sign3.log | `../plan/solved_M48.rts 0.3,2.4,4 --kt=80 --plan_tol=1e-42` | 11:28:35 | 4 signs; no exit code (stopped or running) |
| plan/sign3.log | `e8_M64.rts -0.045,0.045,4` | 11:29:07 | 4 signs; no exit code (stopped or running) |
| plan/sign3.log | `e8_M64.rts -0.045,0.045,4 --kt=60 --plan_tol=1e-38` | 11:30:59 | 4 signs; no exit code (stopped or running) |
| plan/sign3.log | `e8_M64.rts -0.045,0.045,4 --kt=80 --plan_tol=1e-42` | 11:33:16 | no exit code (stopped or running) |
| plan/tail.log | `../plan/solved_M48.rts --scan=-0.045,0.045,4` | 12:24:03 | D 3.003 M 48; 4 signs; exit 1 |
| plan/tail.log | `../d3003/solved_M64.rts --vectors=../d3003/r64.bin --refine=1 --out=../plan/r64_38.bin` | 12:27:14 | D 3.003 M 64; 1 vectors; exit 0 |
| plan/tail.log | `../d3003/solved_M64.rts --vectors=../d3003/r64.bin --refine=1 --out=../plan/r64_30.bin --kt=40 --plan_tol=1e-30` | 12:32:15 | D 3.003 M 64; 1 vectors; exit 0 |
| q/jobs/10_e8.log | `e8_M64.rts --vectors=v_e8_M64.bin --refine=3 --out=r_e8_M64.bin` | 09:05:44 | D 3.000078717 M 64; 2 vectors; exit 0 |
| q/jobs/30_d12box_M48.log | `s2_d12_M48.rts --box=0.72,2.5,-0.05,0.55` | 09:32:49 | D 12 M 48; box 0.72..2.5 + (-0.05..0.55)i: 10; exit 0 |
| q/jobs/30_d12box_M48.log | `s2_d12_M48.rts --box=0.256,0.72,-0.05,0.55` | 11:09:21 | D 12 M 48; no exit code (stopped or running) |
| q/r_e8_M64.log | `e8_M64.rts --vectors=v_e8_M64.bin --refine=3 --out=r_e8_M64.bin` | 09:05:44 | D 3.000078717 M 64; 2 vectors; exit 0 |
