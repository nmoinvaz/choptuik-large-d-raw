# I1272-mac-mp: the second S1 zero at M = 5 and 7 in multiprecision (m7_zero_mp.py --M), with the known zero as control

Machine: MacBook Air M5 (macOS 27, Apple silicon), the coordinator's machine, one process at a time under `nice -n 10`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1272
Code: branch `wip/i1272-mp` of choptuik-large-d, `solver/proof/m7_zero_mp.py` with `--M` (default 7, unchanged), on
`certify_M.py`'s numerics (`numerics_point`: Taylor order 30, 256 bits, local tolerance 1e-32, placeholder start
series; Newton steps at 768 bits). Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0 (no gmpy2).

The M = 7 check is unchanged by `--M`: `m7_zero_mp.py check --zero=data/M7_zero_mp.json --rho=0.2 --xi1=0.3 --mixed`
printed the same lines before and after the change (`m7check/`).

The start series at r0 0.0622 (M = 5): its smallest term is 1e-64.0 at the known zero and 1e-54.7 at the second
zero's seed (both at j 132-135 of 169), so the start is not what limits either zero.

## Written down before the runs (2026-12-19 01:30 UTC)

The issue's rule is unchanged: the second zero counts as converging when it survives at M = 5 and 7, with
|F7/F5| <= 0.2 at the M = 5 zero, and an M 5 -> 7 shift smaller than the M 3 -> 5 shift.

Every run: rho = xi1 = 0.12 (ray 5pi/16 from r0 to 0.12, arc at 0.12, all conditions at its end; notes/P6_scope.md
8.1), modes H and full alternating (`--modes=H,full`, repeated), the floor rule of AGENTS.md as the stop (a full step
that cuts max|g| by less than 10x with max|dz| <= 1e-12), at most 16 iterations. Stopped by hand if max|g| is not cut
by 10x over 3 iterations away from the floor, or if steps 2-4 together pass 6 h of compute.

### Control (`control/`): the known M = 5 zero from a displaced seed

- Seed: the certified zero (`solver/proof/logs/A_M2_krawczyk_M5_1e-10.log`; A in [2.71857918921174,
  2.71857918921175], w/w_inf in [0.999228403206567, 0.999228403206568]) with its harmonics B3, C3, B5, C5 unchanged,
  and (A, w/w_inf) moved by (+0.005, +0.0025): one winding cell of the second zero's M = 5 grid (gz2f, A step 0.005,
  w step 0.0025), the size of its location's uncertainty.
  `--p=2.72357918921174,1.001728403206567,0.149203574911447,0.0147190524902513,0.00840534690576166,0.00147034518159157`
- Prediction: the run stops at the floor rule with its zero within 1e-12 of the certified zero in both A and
  w/w_inf. PASS iff it does; otherwise the control FAILS and the work stops there.

### Control result (01:50 UTC): PASS

`control/run.log`, `run.stdout`, record `control/zero.json`, `summary.txt` (`python3 summary.py control
control/zero.json`; with `--mutate`, the certified A moved by 2e-12, it fails: `summary_mutate.txt`). 15 evaluations,
1301 s. The run stopped at the floor rule (iteration 14: the full step of iteration 13, 3.8e-53, cut max|g| by 0.59).
Its zero, A = 2.71857918921174241298, w/w_inf = 0.99922840320656778341, lies inside the certified enclosure in both
(distance 0 against the bar 1e-12); max|g| 5.3e-65, full Newton step 3.8e-53. The full steps, after each H step:
5.2e-3, 1.0e-4, 8.7e-8, 1.8e-14, 1.6e-27, 3.8e-53. Before the inner conditions were tuned the outer step was wrong
(iteration 1: +9e-5 in A, away from the zero, with the inner residual at 1.3e-13 and the outer Schur complement at
3.6e-14 and 5.3e-15).

### Step 3 (`m5/`): the second zero at M = 5

- Seed: (A, w/w_inf) = (3.661721, 1.102855), the bilinear zero of the winding cell of `I1272-mac/m5/gz2f` (A
  3.660-3.665, w/w_inf 1.1025-1.1050), with B3, C3, B5, C5 the final x of the fixed-(A, w) solve at the cell's nearest
  corner, (3.660, 1.1025): `I1272-mac/m5/fx/gz2f_g0002.log` (r3 5.5e-3 in hier_nb's units at radius 0.15).
  `--p=3.661721,1.102855,0.280449787,0.019463919,0.022415682,0.002798224`
- Pilot: iteration 0 alone (`--max_iters=1`), timed; then the same command with `--resume --max_iters=20`.
- Prediction: the run stops at the floor rule at a zero in A 3.655-3.670, w/w_inf 1.100-1.1075 (the cell and one
  neighbour on each side), with |F5/F3| near the grid's 0.081. A zero outside that box, or no floor, is reported as it
  is.
- Pilot (01:51-01:55 UTC, `m5/pilot.stdout`, under `/usr/bin/time -l`): iteration 0 took 226 s (149 ray and 156 arc
  steps; the control's took 65-122 s with 136 and 136), 58 MB resident. max|g| 4.8e-9 at the seed (outer 4.3e-10,
  inner 4.8e-9; the control's seed had 3.6e-8), H step 6.1e-4, full step 4.3e-4 (outer) and 1.1e-4 (inner): the
  same regime as the control's start.
- Forecast: about as many iterations as the control (15), at about 230 s each: about 1 h, at most 20 iterations (77
  min). The run resumes from the pilot's record: `--resume --max_iters=20`, same modes.

### Step 3, iterations 0-4 (H and full alternating), stopped 02:18 UTC, and the restart with --modes=auto

`m5/pilot.stdout` (iteration 0), `m5/run_part1.stdout` (1-4), `m5/run.log`, `m5/zero.json`. The H steps cut the
inner residual only 10-50 times (4.8e-9 -> 4.4e-10 -> [full] 2.3e-9 -> 4.2e-11 -> [full] 4.7e-10), against the
control's 3.6e-8 -> 1.3e-13 and 2.3e-12 -> 2.6e-18. The full steps after them were set by that residual (leakage 0.34
against an outer Schur complement of 2.8e-12 and 2.2e-14 at iteration 3, `m7_zero_mp.py structure`), not by the outer
conditions: they moved (A, w/w_inf) by (+6.6e-3, +2.9e-3) and (+9.8e-3, +2.3e-3), to (3.678159, 1.108107), while the
full step after the next H step pointed back by 2.2e-3. So the run was stopped after iteration 4 (an H step) and
resumes from its record with `--modes=auto` (choptuik-large-d 4c307a76): an H step while the H step is
above 1e-9, else a full step. In the control the full steps that worked followed H steps of 9e-8 or less and
evaluations whose H step was 2.9e-11 or less.

- Prediction and stop rule unchanged (the floor rule; stopped by hand if max|g| is not cut by 10x over 3 iterations
  away from the floor), now at most 26 iterations in all.

### Step 3, iterations 5-16 (`--modes=auto`, 4c307a76), stopped 02:54 UTC, and the restart with e2f91878

`m5/run_part2.stdout`. With the inner tuned (H step 9.1e-14 at iteration 7, inner residual 1.1e-19) the full step went
from (3.678159, 1.108107) back to (3.660501, 1.103490), and after more H steps one of 1.4e-3 reached (3.661869,
1.102983), inside the winding cell. Then 4c307a76's auto took full steps in a row (iterations 14-16, each H step below
1e-9), and the outer steps did not converge: 1.0e-8, 7.1e-6, 6.1e-9 (max|g| 4.5e-13, 6.9e-20, 3.9e-16). In the
control every full step followed an H step. So the run was stopped during iteration 17's evaluation and resumes from
iteration 16's full step with e2f91878's auto: an H step after every full step, and while the H step is above 1e-9.

- Prediction and stop rule unchanged, at most 30 iterations in all.

### Step 3 result (03:15 UTC): the second zero at M = 5

`m5/run_part3.stdout` (iterations 17-25), record `m5/zero.json`, `m5/summary.txt` (`python3 summary.py zero
m5/zero.json 3.770594553,1.128592497 3.661721,1.102855 3.6696,1.09884`). Stopped at the floor rule at iteration 25
(the full step of iteration 24, 4.8e-59, cut max|g| by 0.36). 26 evaluations, 4823 s (plus about 35 s of two
evaluations cut short by the restarts).

- Zero (iteration 24): A = 3.66191024059821195759, w/w_inf = 1.10297418270146231911; max|g| 5.6e-64, full Newton
  step 4.8e-59 (outer) and 2.5e-59 (inner). Full steps from iteration 18 on, each after an H step: 7.5e-9, 2.7e-16,
  5.8e-31, 4.8e-59.
- |F3/F1| = 0.076820, |F5/F3| = 0.080366.
- In the predicted box (A 3.655-3.670, w/w_inf 1.100-1.1075) and inside the winding cell, 2.2e-4 from its bilinear zero
  (3.661721, 1.102855).
- Shift from the M = 3 zero (3.770594553, 1.128592497): A -0.1086843, w/w_inf -0.0256183 (norm 0.1116628).

### Step 4 (`m7/`): the second zero at M = 7

- Seed (`m7/seed.txt`, `python3 seed7.py m5/zero.json <I82-win2/sigF_w1.10_K45_J1500_p1280.json>`): the M = 5 zero
  (60 digits) with B7 = 0.00185161023384, C7 = 0.000362310416183 from the summed amplitude series at A = 3.66191 (w/w_inf
  1.10; `m7/seed_series.txt`).
- `--M=7 --rho=0.12 --modes=auto` (e2f91878): H steps at the M = 5 zero's (A, w) until the H step is below 1e-9. The
  iterate before the first full step carries the M = 7 harmonics tuned there, and gives |F7/F5| at the M = 5 zero.
- Pilot: iteration 0 alone, timed; then `--resume --max_iters=30`.
- Prediction: the run stops at the floor rule; |F7/F5| near 0.08 (the series' 0.082 at this A, hier_nb's untuned 0.081
  at M = 7); the M 5 -> 7 shift of order 1e-3 in A and w/w_inf (the known zero's was +6.6e-4, +8.0e-4), far below the
  M 3 -> 5 shift's 0.11.
- Stop: the floor rule; 30 iterations; by hand if max|g| is not cut by 10x over 3 iterations away from the floor, or
  when steps 2-4 together reach 6 h of compute (step 4 then has about 4.2 h).
- Then `m7_zero_mp.py check --M=7 --zero=m7/zero.json --rho=0.2 --xi1=0.3 --mixed`: PASS iff the full Newton step at
  the zero is at most 1e-20 on the certificate's system (notes/P6_scope.md 8.1).

### Step 4 pilot at rho 0.12 (03:15-03:24 UTC): stopped, the arc crawls

`m7/pilot_rho012.log`, `.stdout`. Iteration 0 from the seed: the ray took about 250 steps, then the arc's step fell
from 5e-3 to 9.6e-4 at t 0.908 and on to 5.6e-5 at t 0.972 after 550 steps (516 s), falling about linearly toward t
0.98: the solution nears a singularity close to the arc. This is what #360's first run at rho 0.15 did (raw
`I360-mac`, run 1), where the start's raw harmonic-7 jump was 22, outside the linear range: here the series' B7, C7
and the M = 5 values of B3-C5 are not tuned to M = 7's inner conditions. Stopped by its pid, no record written.

### Step 4a (`m7/tune010/`): the M = 7 harmonics at the M = 5 zero's (A, w), at rho = xi1 = 0.10

The raw jumps at 0.10 are smaller than at 0.12 by about e^{1/(2 0.12^2) - 1/(2 0.10^2)} (0.10/0.12)^{2<F^2>} = 2e-8
(<F^2> = 6.7), as 0.12 was smaller than 0.15 for #360.

- Same seed, `--rho=0.10 --modes=H`: H steps only, at the M = 5 zero's (A, w). Pilot: iteration 0, timed.
- Stop: when the H step is below 1e-20 (then resume to step 4b), or 8 iterations, or the arc crawls as above.
- Prediction: no crawl at 0.10; the H steps converge (each cuts the inner max|g| by more than 10x); |F7/F5| near 0.08.
- Step 4b: from 4a's last point, `--rho=0.12 --modes=auto`, the system of the M = 5 zero, to the floor; then the check.
- Step 4a pilot (03:24-03:30 UTC, `m7/tune010/pilot.stdout`): iteration 0 took 345 s (203 ray and 235 arc steps), no
  crawl. max|g| 2.7e-7 (inner; outer 2.0e-9), H step 4.4e-5 (B7 -4.4e-5, C7 -3.6e-5, B3-C5 at most 5.8e-6). Forecast:
  3-5 more H steps at about 350 s; resumed with `--resume --max_iters=8`.
- Step 4a, iterations 1-3 (`m7/tune010/run_it1-3.stdout`, record `m7/tune010/zero.json`), stopped 03:41 UTC during
  iteration 4: inner max|g| 2.7e-7 -> 2.4e-13 -> 1.1e-11 -> 5.0e-19 with H steps 4.4e-5, 2.6e-4, 2.7e-8, but then an
  H step of 9.5e-4 (C3 +9.5e-4, B3 -7.2e-4). At 0.10 the harmonic-3 block with the higher harmonics eliminated has
  singular values 1.5e-17 at iteration 3 (2.4e-7 at the untuned seed; `m7_zero_mp.py structure`), next to an outer
  Schur complement of 2e-21: B3, C3 are nearly as weakly held by the inner conditions as (A, w) are, so at a fixed
  (A, w) off the zero the inner solution lies far along that direction. The H step was not taken: step 4b starts from
  iteration 3's point (`m7/seed_4b.txt`), where the inner conditions hold to 5.0e-19 at 0.10.
- At that point, the M = 5 zero's (A, w) with the M = 7 harmonics tuned at 0.10 (`m7/tune010/summary_it3.txt`):
  |F3/F1| 0.076835, |F5/F3| 0.081324, **|F7/F5| = 0.081249** (rule: at most 0.2). Its B5-C7 move by at most 1.0e-4
  with the untaken H step.

### Step 4b (`m7/`): the M = 7 zero at rho = xi1 = 0.12

- Start: `m7/seed_4b.txt`. `--M=7 --rho=0.12 --modes=auto` (e2f91878). Pilot: iteration 0, timed; then
  `--resume --max_iters=30`.
- Prediction and stop rule as in step 4 above. Expected inner max|g| at the start about 5e-19 / 2e-8 = 3e-11 (the M = 5
  run started at 4.8e-9), no crawl.
- Step 4b pilot (03:42-03:45 UTC, `m7/pilot.stdout`): iteration 0 took 238 s (242 ray and 197 arc steps), no crawl.
  max|g| 8.5e-11 (inner; outer 1.2e-12), H step 9.6e-4 (the soft harmonic-3 direction again), full step 3.1e-3
  (outer). Forecast: about as many iterations as the M = 5 run (26) at about 240 s, about 1.7 h; resumed with
  `--resume --max_iters=30`. Steps 2-4 had used about 2.2 h of compute by then.

### Step 4b stopped by the stall rule (03:56 UTC)

`m7/run_it1-3.stdout`, record `m7/zero.json`, `m7/structure_it0-3.txt` (and `m7/tune010/structure_it0-3.txt`).

| it | mode | max\|g\| | inner | outer | H step | full step (outer) | s |
|---|---|---|---|---|---|---|---|
| 0 | H | 8.5e-11 | 8.5e-11 | 1.2e-12 | 9.6e-4 | 3.1e-3 | 238 |
| 1 | H | 1.4e-2 | 1.4e-2 | 1.0e-4 | 1.6e-6 | 5.5e-5 | 198 |
| 2 | H | 2.0e-7 | 2.0e-7 | 1.5e-9 | 5.1e-7 | 1.5e-5 | 202 |
| 3 | H | 9.8e-9 | 9.8e-9 | 9.7e-11 | 1.6e-5 | 1.3e-5 | 226 |

The first H step (B3 -7.2e-4, C3 +9.6e-4 at fixed (A, w)) took the inner jumps out of the linear range (1.4e-2). At
0.12 the harmonic-3 block is 195 in raw units but 8e-10 with harmonics 5 and 7 eliminated (their blocks 2.7e4 and
8.8e5): eleven orders cancel, so a small residual in harmonics 5 and 7 becomes a large move of B3, C3. The H steps after
it cut max|g| to 2.0e-7 and 9.8e-9 but grew again (5.1e-7, then 1.6e-5): not the quadratic phase. Over iterations 0-3
max|g| rose from 8.5e-11 to 9.8e-9, so the stall rule (a cut of 10x over 3 iterations away from the floor) stopped the
run, and the task with it. At iteration 0 the full step's inner part (B3 -6.4e-4, C3 +1.0e-3) matched the H step, with
(A, w) moved by (-3.1e-3, -1.6e-3): the move along that direction is real coupling to (A, w), which an H step at fixed
(A, w) leaves out.

Compute in steps 2-4: control 1301 s, step 3 4823 s (plus about 60 s cut short at the restarts), step 4 pilot 516 s,
step 4a 961 s (plus about 25 s), step 4b 864 s (plus about 15 s): about 8565 s, 2.4 h.

**Verdict by the issue's rule: undecided.** The second zero survives at M = 5 (found and converged in multiprecision),
and |F7/F5| at the M = 5 zero is 0.0812 (bar 0.2), but no M = 7 zero was reached, so the M 5 -> 7 shift is not known.

### The M = 5 second zero on the certificate's system (`m5/check*`), written 03:58 UTC before the runs

The hier_nb M = 5 solves of the second zero failed at xi1 0.2 (|r3| 230), so its place was not tested against the
radius. `m7_zero_mp.py check --M=5 --zero=m5/zero.json --rho=0.2 --xi1=0.3 --mixed` (outer conditions at 0.3, inner at
0.2) tests it: PASS iff the full Newton step at the zero is at most 1e-20 in every coordinate, on that system and on
all conditions at 0.3. Control: the same with `--mutate=shift --tilt=m5/check.json` (A + 1e-18 along the tilt) must
FAIL. Prediction: PASS, with a full step near the 0.12 run's 1e-59 times the change of conditioning, and the control
fails with a step of about 1e-18. Two evaluations, about 10 min.
- Result (04:01 UTC): **PASS**. `m5/check.stdout`, `check.log`, record `m5/check.json`: on the certificate's system
  max|g| 2.3e-36, full Newton step 9.7e-40 (outer) and 1.6e-40 (inner); all conditions at 0.3: max|g| 4.1e-35, full
  step 3.2e-46 and 1.3e-46 (217, 104, 35 steps, 116 s). The control (`m5/check_mutate.stdout`, `.log`) returns a full
  step of 1.00e-18 and fails (exit 1), as required. So the M = 5 second zero found at 0.12 is the zero of the system
  at 0.2 and 0.3 as well, to 1e-39: the radius test the double-precision solves could not make.

## Step 5: the M = 7 second zero by three pilots (written 2026-12-19 04:08 UTC, before any of them ran)

Code: choptuik-large-d main 0d93772a (m7_zero_mp.py with `--M` and `--modes=auto`). Each pilot starts from step 4a's
last point (`m7/seed_4b.txt`: the M = 5 zero's (A, w) with the M = 7 harmonics tuned at 0.10) and makes one step,
then one more evaluation that measures it, so two evaluations (about 8 min). They run in this order, and the first one
that passes is run on to the floor; the rest are not run.

- **Pass, for every pilot:** max|g| at the evaluation after the pilot's step is below max|g| at the evaluation that
  chose it (at 0.12 that is 8.5e-11, step 4b's iteration 0), and that evaluation ends without the arc crawling (the
  step 4 pilot's sign of a nearby singularity). Step 4b's H step failed this: 8.5e-11 -> 1.4e-2.
- **(a) a full step first**, `m7/pa/`: `--M=7 --rho=0.12 --modes=full,auto --max_iters=2`. Iteration 0's evaluation
  repeats step 4b's (8.5e-11; full step (A, w) by (-3.1e-3, -1.6e-3), B3 -6.4e-4, C3 +1.0e-3). Prediction: pass. The
  move of B3, C3 that took the H step out of the linear range came with no move of (A, w); the full step moves them
  together, along the direction the outer conditions are coupled to. At M = 5 full steps of 6.6e-3 and 9.8e-3 from
  untuned states kept max|g| at 2.3e-9 and 4.7e-10 (step 3, part 1).
- **(b) a damped step along that full step**, `m7/pb/`: the same with the first step 0.1 times the full step (B3, C3
  then move by about 1e-4), from a mode `full:0.1` added to m7_zero_mp.py only if (a) fails. Prediction: pass if (a)
  fails by nonlinearity, since g's second-order part falls by 100.
- **(c) radius 0.11**, `m7/pc/`: `--M=7 --rho=0.11 --modes=auto --max_iters=2` (H first, as at M = 5). The raw jumps
  at 0.11 are about 4e-4 of those at 0.12 (e^{1/(2 0.12^2) - 1/(2 0.11^2)} (0.11/0.12)^{13.4}), while the harmonic-3
  conditions are less weak than at 0.10. Pass measured against its own iteration 0.
- **The winner's run:** resumed from the pilot's record with `--resume --max_iters=30`, same modes. Stop: the floor
  rule; 30 iterations; the stall rule (max|g| not cut by 10x over 3 iterations away from the floor); or 4 h of compute
  for step 5 in all. Prediction: the floor, with the M = 7 zero within about 1e-3 of the M = 5 zero in A and w/w_inf
  (the known zero's M 5 -> 7 shift was +6.6e-4, +8.0e-4), so the M 5 -> 7 shift (norm) far below the M 3 -> 5 shift's
  0.1117, and the zero converging by the issue's rule.
- **Then** `m7_zero_mp.py check --M=7 --zero=<winner>/zero.json --rho=0.2 --xi1=0.3 --mixed --out=<winner>/check.json`:
  PASS iff the full Newton step is at most 1e-20; and `--mutate=shift --tilt=<winner>/check.json`: must exit 1.
- **No pilot passes:** stop, report why and the next option, and start nothing more.

### Pilot (a): FAIL (04:24 UTC)

`m7/pa/pilot.stdout`, `run.log`, record `m7/pa/zero.json`. Iteration 0 repeated step 4b's evaluation to the printed
digits (max|g| 8.480e-11, 242 and 197 steps, 277 s) and took the full step: (A, w) by (-3.11e-3, -1.56e-3), B3
-6.41e-4, C3 +1.00e-3, B5 -5.8e-5, C5 +1.1e-4, B7 -6.0e-6, C7 +1.2e-5. Iteration 1 (669 s, under a load average near
60 from other jobs; no crawl, the same 242 and 197 steps): max|g| **1.2e-2** (inner 1.2e-2, outer 1.1e-4). The full
step leaves the linear range as the H step did (1.4e-2): moving (A, w) with B3, C3 does not help.

### Pilot (b), changed before running: the damped point from (a)'s record, no code change

The point 0.1 of the way along (a)'s full step is p_in + 0.1 (p_out - p_in) of (a)'s iteration 0, from its 60-digit
p_in and p_out (`damp.py m7/pa/zero.json 0 0.1` -> `m7/seed_pb.txt`; with 1 and 0 the script gives p_out and p_in
string for string). So (b) needs one evaluation, at that point (`m7/pb/`, `--max_iters=1`), and no `full:0.1` mode.

Prediction, revised from (a)'s numbers: FAIL. If max|g| along the step is (1 - lam) 8.5e-11 + lam^2 Q with Q = 1.2e-2
(from lam = 1), lam = 0.1 gives about 1.2e-4, far above 8.5e-11; a damping that passes would be lam < sqrt(8.5e-11 /
1.2e-2) = 8e-5, a step too small to use. Run as the task orders, also to measure how max|g| scales with the step.

### Pilot (b): FAIL (04:30 UTC)

`m7/pb/pilot.stdout`, `run.log`, record `m7/pb/zero.json`: at the damped point max|g| **1.31e-4** (inner 1.31e-4,
outer 1.2e-6; 323 s, 242 and 197 steps, no crawl), against 8.5e-11 before the step. Predicted 1.2e-4: max|g| is
quadratic in the step along (a)'s direction (1.2e-2 at 1, 1.3e-4 at 0.1, ratio 92). So along that direction the
linear term (8.5e-11 over a step of about 3.5e-3) is outweighed by the quadratic one beyond a step of about 2e-11
in p, and Newton from step 4a's point is far outside its convergence region at 0.12. At the damped point Newton's
full step is 6.2e-7 and its H step 5.5e-8: the linearization there points to a nearby point, not to (a)'s target.

### Pilot (c), prediction revised before running

Same as written above (`--rho=0.11 --modes=auto --max_iters=2` from `m7/seed_4b.txt`, `m7/pc/`). The same kind of H
step raised max|g| by 45x at 0.10 (step 4a: 2.6e-4, from 2.4e-13 to 1.1e-11, after which the H steps converged) and by
1.6e8x at 0.12 (step 4b: 9.6e-4). Scaled to one step size and interpolated in the logarithm, 0.11 sits near 1e5x:
predicted FAIL.

### Pilot (c): FAIL (04:51 UTC). No pilot passes; step 5 stops here.

`m7/pc/pilot.stdout`, `run.log`, record `m7/pc/zero.json`. At 0.11 step 4a's point has max|g| 2.0e-14 (442 s; 224 and
214 steps), 2.4e-4 of its 8.5e-11 at 0.12, and the H step is the same move (B3 -7.3e-4, C3 +9.5e-4). After it max|g|
is **3.3e-6** (758 s, no crawl): up by 1.6e8, the same factor as at 0.12 (8.5e-11 -> 1.4e-2). The jumps scale with
the radius, but the ratio of the step's second-order part to its first-order part does not, so a smaller radius does
not widen Newton's region here.

| pilot | max\|g\| before | after | factor | verdict |
|---|---|---|---|---|
| (a) full step, 0.12 | 8.5e-11 | 1.2e-2 | 1.4e8 | FAIL |
| (b) 0.1 of that step, 0.12 | 8.5e-11 | 1.3e-4 | 1.5e6 | FAIL |
| (c) H step, 0.11 | 2.0e-14 | 3.3e-6 | 1.6e8 | FAIL |

Why. Along the step (a)'s and (b)'s g fit (1 - lam) g0 + lam^2 Q component by component (0.01 times (a)'s g is (b)'s
to within 25%), with |Q| 1.2e-2 against |g0| 8.5e-11. After a step every component grows, the outer conditions too (1e-4),
but one Newton step on the harmonics (all of size 1e-6) brought step 4b from 1.4e-2 to 2.0e-7 in every component,
outer ones included (1.0e-4 to 1.5e-9): the growth comes from harmonics 5 and 7, whose raw blocks (2.7e4, 8.8e5) turn
the 1e-3 move of B3, C3 into large second-order residuals that leak into the rest. The H steps that hurt are the ones
that move B3, C3 at fixed (A, w) (9.6e-4 at 4b's iteration 0, 1.6e-5 at its iteration 3).

Next option (not started): a nested step, as hier.py's levels do. After each full step, Newton steps on B5-C7 alone
(their blocks are well conditioned) until harmonics 5 and 7 are back at the linear level, then the next full step;
no H step on B3, C3 at fixed (A, w). Pilot: from (a)'s point after its full step (`m7/pa/zero.json`, iteration 0's
p_out, max|g| 1.2e-2), two or three such B5-C7 steps, then one full step; pass if max|g| falls below 8.5e-11 and the
full steps shrink. It needs a mode for a Newton step on a subset of the harmonics in m7_zero_mp.py (a few lines).

Compute in step 5: (a) 946 s, (b) 323 s, (c) 1200 s, about 41 min (under load averages of 5-66 from other jobs).

## Step 6: the nested step at M = 7 (written 2026-12-19 04:56 UTC, before the pilot ran)

Code: choptuik-large-d main 057e1cf7 plus the new modes `H5` and `nest` in `m7_zero_mp.py` (commit named in the
report). H5 is a Newton step on B5-C7 alone, with A, w/w_inf, B3, C3 held (the Dg block of harmonics 5 and 7). nest
takes H5 after a full step and while the H5 step is above `--auto_h` (1e-9), else a full step. The existing modes'
output is unchanged (`h5verify/`: the M = 7 check and one control iteration, compared with the stored ones).

- Start: (a)'s point after its full step (`m7/seed_nest.txt`, equal to `m7/pa/zero.json` iteration 0's p_out), where
  max|g| is 1.2e-2 (outer 1.1e-4) at rho 0.12.
- Pilot (`m7/nest/`): `--M=7 --rho=0.12 --modes=H5,H5,nest`, run to the evaluation after the first full step (at most
  six evaluations, about 25 min at 240 s each).
- **Pass:** at the evaluation after the first full step, max|g| is below 8.5e-11, and the full step proposed there is
  smaller than the full step taken. **Fail:** either does not hold, or a fourth H5 step comes before any full step (H5
  steps not converging), or an arc crawls.
- Prediction: pass. The blocks of harmonics 5 and 7 (2.7e4, 8.8e5 in raw units, 0.07 and 8.8e5 with the higher one
  eliminated) are well conditioned, so the H5 steps should cut the residual from harmonic 5 up quadratically, from
  1.2e-2 to below 1e-20 in two or three steps, and with it the leaked part of the outer and harmonic-3 residuals (one
  all-harmonic step cut step 4b's outer residual from 1.0e-4 to 1.5e-9). The full step's outcome is the less certain
  part.
- **If it passes:** resume the same record with `--modes=H5,H5,nest --resume --max_iters=40` to the floor rule (stop
  also by the stall rule, or when step 6 reaches 2 h of compute). Then `check --M=7 --zero=m7/nest/zero.json --rho=0.2
  --xi1=0.3 --mixed --out=m7/nest/check.json` (PASS iff the full step is at most 1e-20) and its `--mutate=shift
  --tilt=m7/nest/check.json` control, which must exit 1. Then the M 5 -> 7 shift and the verdict by the issue's rule.
- **If it fails:** stop and report, starting nothing more.

### Step 6 result (2026-12-19 05:36 UTC): FAIL by the pass rule

`m7/nest/run.log`, record `m7/nest/zero.json` (4 iterations). Code 76e8a673 (modes H5 and nest; `h5verify/`: the M = 7
check prints the same lines as before apart from clock and seconds, its JSON is the same apart from git, command and
sec, and the M = 5 control's iteration 0 record is identical apart from sec). Started 05:07:30 UTC, stopped by hand at
05:35:10 UTC after the deciding evaluation (it 3), during it 4's evaluation. Compute 1635 s for the pilot, plus 408 s
and 243 s for the two checks of the code.

| it | step taken | max\|g\| | outer | from harmonic 5 up | full step | H step | H5 step |
|---|---|---|---|---|---|---|---|
| 0 | H5 | 1.205e-2 | 1.06e-4 | 1.20e-2 | 3.15e-6 | 1.67e-6 | 2.36e-7 |
| 1 | H5 | 6.43e-8 | 4.10e-10 | 6.43e-8 | 6.93e-5 | 8.82e-6 | 1.55e-7 |
| 2 | full | 1.52e-10 | 1.46e-12 | 1.52e-10 | 7.94e-5 | 5.95e-5 | 1.62e-15 |
| 3 | (H5, not evaluated) | 3.08e-6 | 2.73e-8 | 3.08e-6 | 4.10e-8 | 1.48e-9 | 4.72e-10 |

- **Pass rule:** max|g| after the full step is 3.08e-6, above 8.5e-11: FAIL. The full steps shrink: (a)'s 3.11e-3, then
  7.94e-5, then 4.10e-8 proposed at it 3 (PASS for that clause).
- The H5 steps converge quadratically: 2.36e-7, 1.55e-7, then 1.62e-15. Two of them took every component of g from
  1.2e-2 to 1.5e-10, the outer ones from 1.1e-4 to 1.5e-12.
- The full steps contract quadratically when harmonics 5 and 7 are re-tuned between them: |s_next| / |s|^2 is 8.2
  ((a)'s step to it 2's) and 6.5 (it 2's to it 3's), measured on the largest component, which is A in all three.
- max|g| after the full step is all in the rows from harmonic 5 up (3.08e-6; outer 2.7e-8), the stiff rows the full
  step detunes, and the H5 step that re-tunes them is 4.7e-10. The two converged runs on record also had max|g| above
  8.5e-11 right after a full step: the M = 5 second zero at it 8 (5.1e-10) and it 11 (8.6e-10), and the stored M = 7
  first zero at it 2 (5.5e-10). The clause tests a number the full step always raises on this system.
- Prediction made before the run: pass, with the H5 steps taking the residual from harmonic 5 up below 1e-20 in two or
  three steps. Both were wrong: the pilot failed, and two H5 steps left 1.5e-10 there (the H5 step they then proposed
  is 1.6e-15, so the residual sits in the stiff rows, whose gain is about 1e5).
- **Next option, not started:** resume `m7/nest/zero.json` with `--modes=H5,H5,nest --resume --max_iters=20` (its last
  p_out has it 3's H5 step applied), with the pass rule at the evaluation after the H5 step that follows each full
  step: max|g| below 8.5e-11 there and each full step below 10 |s_prev|^2. Prediction: it 4 gives max|g| near 1e-15
  and a full step near 1e-14 (6.5 x (4.1e-8)^2), then full steps near 1e-27 and 1e-54 and the floor after about eight
  more evaluations (about 50 min at this load), then the check and its shift control.

## Step 7: the nested schedule to the floor (written 2026-12-19 05:42 UTC, before the run)

Code: main 25bfcafc (m7_zero_mp.py as of 76e8a673). Resume `m7/nest/zero.json` (its last p_out has it 3's H5 step
applied) with `--M=7 --rho=0.12 --modes=H5,H5,nest --resume --max_iters=20`, log `m7/nest/run7.log`.

- **Run rule (the coordinator's, fixed before the run):** at the evaluation after the H5 step that follows each full
  step, max|g| is lower than at the previous such evaluation, and each full step is at most 10 |s_prev|^2. Any miss
  stops the run. `rule7.py m7/nest/zero.json` checks it after every evaluation (exit 1 at a miss; |s| is the largest
  component; (a)'s full step, 3.109e-3, counts as the first full step, so the previous such evaluation for it 4 is it 1,
  6.43e-8; against it 2's 1.52e-10 too, the reading where it is the evaluation the next full step is taken from). Its
  controls: `rule7.py --selftest` (planted records; the rising-g and the too-large-step ones must miss) and
  `rule7.py m7/nest/zero.json --mutate` (factor 1: misses at it 2), both seen to fire before the run.
- **Zero rule:** it counts only if `check --M=7 --zero=m7/nest/zero.json --rho=0.2 --xi1=0.3 --mixed` passes at
  1e-20 and its `--mutate=shift --tilt=m7/nest/check.json` control exits 1.
- **Stops:** the floor rule, a miss of the run rule, max_iters 20, or 1.5 h of compute for step 7.
- **Prediction** (the linear model from it 3's Dg; the quadratic constants measured in step 6):
  - My step 6 report said it 4's full step would be near 1e-14. That was wrong: an H5 step holds A, w, B3, C3, so it 4's
    full step is it 3's, 4.10e-8 (the linear model gives 4.098e-8 again), against the bound 6.3e-8.
  - it 4: max|g| near 1e-15 (rows 0-3 near 3e-16 by the linear model, harmonic 5 up near 1e-15 from the H5 step's
    quadratic remainder, 6.3e3 x (4.7e-10)^2), full step 4.10e-8 -> full.
  - Then the full steps near 1.1e-14 (it 6; bound 1.7e-14), 8e-28 (it 8) and then the arithmetic floor at it 10. Between
    them, the evaluation after each full step has max|g| near 490 |s|^2 in the rows from harmonic 5 up (8e-13 at it 5).
  - **Expected miss at the floor:** a full step at the floor is set by the evaluation's precision, not by Newton. Here
    the outer system is near singular (rows 0-3 of 3e-16 give a full step of 4.1e-8), so a residual floor near 1e-60
    puts the floor step near 1e-52, above 10 x (8e-28)^2 = 6e-54. So the step clause will likely miss at it 10, before
    the floor rule can fire at it 11.
  - **What I do then:** I report the miss as the run's stop. If the last full step taken is already below the check's
    bar of 1e-20, I still run the check and its control, since they decide the zero. If a miss comes with a larger step,
    I stop without them.
  - The code's floor check compares max|g| after a full step with the evaluation before it. In this schedule the
    evaluation before is after an H5 step, so a false floor at it 7 needs max|g| at it 6 below 10 x 6e-26. Predicted:
    near 1e-22.
  - The zero: A 3.658880268, w/w_inf 1.101371255, |F7/F5| 0.0812. M 5 -> 7 shift (-3.030e-3, -1.603e-3), norm 3.43e-3,
    against the M 3 -> 5 norm 0.1117. The check: PASS with a full step below 1e-40; the control fails at 1e-18.
  - Time: about 7 evaluations to it 10 at 330-530 s each (40-60 min), plus about 15 min for the check and its control.

### Step 7 result (2026-12-19 05:47 UTC): the run rule missed at it 4; the run is stopped

`m7/nest/run7.log`, record `m7/nest/zero.json` (5 iterations; copies `zero_step6.json` before and `zero_step7.json`
after). Started 05:42:15 UTC, stopped by hand at 05:47:18 UTC, a few seconds into it 5's evaluation, once it 4 missed.
Compute 297 s.

- **it 4** (after it 3's H5 step): max|g| 2.117e-15 (outer 8.6e-17, harmonic 5 up 2.1e-15), H5 step 9.2e-15. The
  max|g| clause holds (2.1e-15 against it 1's 6.43e-8, and against it 2's 1.52e-10 too). The step clause misses: the
  full step is 2.93e-4, with A -2.93e-4 and w/w_inf +1.10e-4, against 10 x (7.94e-5)^2 = 6.3e-8 (`rule7.py`, exit 1,
  `rule7_after_it4.txt`). nest took the step before the miss could be seen. Its p_out is A 3.658587057, w 1.101481369;
  that point was not evaluated.
- **Prediction:** max|g| right (predicted near 1e-15), full step wrong (predicted 4.10e-8, unchanged by the H5 step).
  The linear model from it 3's Dg cannot change the outer part of the full step: an H5 step only moves B5-C7. So the
  change from 4.1e-8 to 2.9e-4 comes from Dg itself, which changed over the H5 step of 4.7e-10.
- **Why:** Dg at it 4 is close to singular.
  - With rows and columns equilibrated (`cond_by_iter.txt`), its condition number is 1.87e19. Along this record it went
    7.3e7, 2.8e12, 8.4e15, 3.9e11, then 1.9e19. The two converged zeros settle at 3.7e14 (M = 5 second zero) and 4.4e15
    (M = 7 first zero), so it 4 is 4000 times worse than either.
  - In raw units, the smallest singular value went from 3.5e-10 at it 3 to 1.5e-17 at it 4.
  - The full step's A part is a near-cancellation: rows 0-3 contribute +1.825 to it and rows 4-7 contribute -1.825.
    The step points along the near-null direction, where Newton's linear model holds only very close to the point.
- **The step clause on the converged runs** (`step_clause_on_converged_runs.txt`): it misses there too.
  - M = 5 second zero: at it 3, 7, 13, 15, 16, 18 and 24.
  - M = 7 first zero: at it 2, 3, 7 and 11. At it 7, in its quadratic phase, the step was 1.24e-20 against 6.3e-21.
  - Both runs went through erratic full steps at well-tuned points and converged anyway. For example, M = 5 took
    1.8e-2 at it 7, where max|g| was 1.1e-19, and 7.1e-6 at it 15, after a step of 1.0e-8. Their conditioning swung the
    same way before settling.
  - This is evidence on the rule, not a change to it. Under the rule the run stays stopped.
- **Next option, not started:** resume `m7/nest/zero.json` as it stands (it 4's step is taken) with
  `--modes=H5,H5,nest --resume --max_iters=20`. Judge it as the converged runs were run: the floor rule plus the stall
  rule (max|g| at the evaluations after the H5 steps cut 10x within three of them), with the zero rule unchanged. No
  prediction of the outcome: the first evaluation should show max|g| near 490 x (2.9e-4)^2, about 4e-5.

## Step 8: the nested schedule under the converged runs' rules (written 2026-12-19 05:52 UTC, before the run)

Code: main 05803d6d (m7_zero_mp.py as of 76e8a673). Resume `m7/nest/zero.json` as it stands (it 4's full step of
2.9e-4 taken; that point was never evaluated) with `--M=7 --rho=0.12 --modes=H5,H5,nest --resume --max_iters=20`,
log `m7/nest/run8.log`. The rule is the coordinator's, fixed before the run (#1272 comment 7861883174):

- **Run:** the floor rule (in the code) and the stall rule. No step clause. `step8.py m7/nest/zero.json` applies the
  stall rule after every evaluation. It looks only at the evaluations after an H5 step, counted from it 5, since
  step 8 starts from a new point. At each such evaluation from the fourth on, the smallest max|g| of the last three
  must be at most a tenth of the smallest before them, else STALL. Its control is `step8.py --selftest`: a planted
  flat sequence must stall, and it does.
- **Record:** `step8.py` also prints the equilibrated condition number of Dg at every evaluation, computed the same
  way as `cond_by_iter.txt` (it reproduces that file's values for it 0-4).
- **Cap:** 1.5 h of compute for step 8. The run stops at 75 min, which leaves about 15 min for the check and its
  control.
- **Zero:** it counts only if `check --M=7 --zero=m7/nest/zero.json --rho=0.2 --xi1=0.3 --mixed` passes at 1e-20 and
  its `--mutate=shift --tilt=m7/nest/check.json` control exits 1.
- **Expected first evaluation (it 5):** max|g| near 490 x (2.9e-4)^2, about 4e-5, mostly in the rows from harmonic 5
  up. 490 is the ratio measured after it 2's full step. No outcome prediction.

### Step 8 result (2026-12-19 06:49 UTC): STALL at it 13; no M = 7 zero

`m7/nest/run8.log`, record `m7/nest/zero.json` (14 iterations; copy `zero_step8.json`), `step8_monitor.txt`,
`step8_positions.txt`. Started 05:53:00 UTC, stopped by hand at 06:49:34 UTC, a few seconds into it 14's evaluation,
once `step8.py` reported the stall. Compute 3388 s for nine evaluations (it 5-13). No check was run.

| it | after | step taken | max\|g\| | outer | full step | H5 step | equilibrated cond | A | w/w_inf |
|---|---|---|---|---|---|---|---|---|---|
| 5 | full | H5 | 3.27e-4 | 2.8e-6 | 1.69e-6 | 3.0e-9 | 2.4e9 | 3.658587057 | 1.101481369 |
| 6 | H5 | full | 4.81e-11 | 3.0e-13 | 5.57e-7 | 1.2e-10 | 1.1e16 | 3.658587057 | 1.101481369 |
| 7 | full | H5 | 9.18e-13 | 8.9e-15 | 3.86e-5 | 1.2e-15 | 1.2e18 | 3.658587614 | 1.101481550 |
| 8 | H5 | full | 3.47e-19 | 1.2e-19 | 9.66e-3 | 1.4e-27 | 2.9e21 | 3.658587614 | 1.101481550 |
| 9 | full | H5 | 2.19e-1 | 1.9e-3 | 5.24e-4 | 5.9e-5 | 3.7e6 | 3.668244776 | 1.098808598 |
| 10 | H5 | H5 | 1.89e-5 | 3.0e-7 | 1.10e-3 | 6.1e-5 | 1.2e10 | 3.668244776 | 1.098808598 |
| 11 | H5 | full | 1.97e-5 | 1.8e-7 | 2.00e-7 | 5.6e-10 | 5.3e10 | 3.668244776 | 1.098808598 |
| 12 | full | H5 | 1.12e-10 | 9.8e-13 | 1.01e-5 | 2.2e-11 | 2.0e16 | 3.668244976 | 1.098808509 |
| 13 | H5 | full (not evaluated) | 7.59e-15 | 2.7e-15 | 2.39e-4 | 7.1e-22 | 5.2e18 | 3.668244976 | 1.098808509 |

- **Stall:** at it 13, the fifth evaluation after an H5 step (6, 8, 10, 11, 13), the best max|g| of the last three
  is 7.6e-15. The bar was a tenth of the best before them (it 8's 3.47e-19), 3.5e-20. The floor rule never fired: no
  full step taken was at or below 1e-12.
- The first evaluation (it 5) had max|g| 3.3e-4, eight times the expected 4e-5.
- **Conditioning:** at every point tuned by H5 steps (it 6, 8, 13) the equilibrated condition number is 1e16-3e21, and
  the full step from it jumps: 5.6e-7, then 9.66e-3 from max|g| 3.5e-19, then 2.39e-4. Just after a full step it is
  2.4e9-2.0e16. The converged zeros settled at 3.7e14 (M = 5 second zero) and 4.4e15 (M = 7 first zero).
  - At it 8 it is 2.9e21. That is 8e6 times the M = 5 second zero's value and 7e5 times the M = 7 first zero's.
- **Where the run went:** the two lowest residuals were at (3.6585876, 1.1014816), max|g| 3.5e-19 at it 8, 3.6e-3
  from the M = 5 second zero; and at (3.6682450, 1.0988085), max|g| 7.6e-15 at it 13, 7.6e-3 from it. The two points
  are 1.0e-2 apart, both with tiny residuals, and from each Newton proposes a step of 1e-4 to 1e-2. The second point
  is 1.36e-3 from S1's zero (3.6696, 1.09884). That is an observation, not a result.
- |F7/F5| at those points: 0.08122 and 0.08192 (0.0812 at the M = 5 zero).
- **Verdict by #1027's rule:** undecided. No M = 7 second zero converged, so it is not shown to survive at M = 7, and
  the M 5 -> 7 shift is not known.
