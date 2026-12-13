# D 3.01075 (M 320, nh chart): frontier probe from three fresh seeds, forecasts written 2026-12-13 05:30 UTC, before the build

Order: t5 hc 05:21 UTC (Nathan: "keep going lower"). Build from b9064340b (`march_rn.py --build ... --delta0 quad --hold_k 60`),
then pilot.py with the M 320 track's stop rules. A gate stop is reported, not halved (dh610 carries the smaller steps).

Seeds (D, Delta): Z1 = dh610's nh3110f (D 3.0110, Delta 2.0803005935 from nh3110r; the polish changes it by about 1e-10),
Z2 = nh31125f (3.01125, 2.0841496735370308), Z3 = nh3115f (3.0115, 2.0879698650 at the start, converged value reported
with its run). Spacings 2.5e-4, 5e-4, 7.5e-4, so P3 = 9.375e-11 (dh610's 3.01075 stale-seed probe had the same three D).

## Build

K3 = start |F| / P3 for the held start: 3.0110 5.41e7, 3.01075 (stale seeds) 1.05e8, 3.010875 (fresh) 1.41e8. K3 has risen at
every step down. K3 here: 2e8 (1e8 to 5e8).

1. Start |F| (held build, kernel line "|F|"): **1.9e-2 (9e-3 to 4.7e-2)**. The gate 1.5e-2 passes with p 0.4.
2. Delta0 (the parabola's own, `--delta0 quad`): **2.0764226250** (computed from nh3110r, Z2, Z3 by Lagrange at 3.01075,
   2.076422624987200372521435077; with Z1 = nh3110f it moves by about 1e-10). The stale probe's Delta after 3 calls was
   2.0764186 (not converged).
3. Converged Delta, parabola minus Delta: +2.5e-7 (1e-7 to 1e-6) (3.0110: +1.6e-7 at P3 1.25e-10), so Delta 2.0764224 (2.0764216 to 2.0764226).
4. Plain control (`--hold_k 0`) start |F|: 1e9 (1e6 to 1e15) (3.0110 2.3e13, 3.010875 1.1e7, 3.01075 stale 1.4e16: no
   trend to follow). It must exit 0.
5. HOLD max change: 8e-3 (4e-3 to 2e-2) (3.010875 4.18e-3, 3.01075 stale 9.9e-3).
6. Margin on the new chart: 5.88e-4 (5.80e-4 to 5.95e-4) (3.0115 5.958e-4, 3.01125 5.948e-4, 3.010875 5.918e-4).
7. min(c - x): -2.40e-3 (-2.36e-3 to -2.46e-3) (3.0115 -2.313e-3, 3.01125 -2.341e-3, 3.010875 -2.384e-3).
8. Plan on the predicted state: 1880 tilted steps (1810 to 1960) (3.0115 1827, 3.01125 2058 total tilted after replan_all
   on the old chart, 3.010875 1858). p 0.1 that it is replaced by Z1's plan (logged).
9. Controls: `--mutate sign` rc 1, `--mutate zero` rc 1 (each before any kernel call on the new chart).

## Solve (|F| after each call, with range; the gate is |F| < 1e-3 after call 3)

Past runs: 3.01075 stale 9.8e-3 -> 1.83e-2, 9.15e-3, 5.33e-3; 3.010875 4.141e-3 -> 3.74e-3, 6.08e-3 (stopped by t5's rule).

10. Call 1: **1.2e-2 (3e-3 to 5e-2)**. Call 2: **1e-2 (1e-3 to 5e-2)**. Call 3: **6e-3 (3e-4 to 5e-2)**.
11. The gate passes (|F| < 1e-3 after call 3): p 0.1. Convergence to 1e-20 within 8 calls: p 0.05. Outcome: a gate stop
    (or the start gate) p 0.9.
12. Per call 1400 s (1250 to 1700) on about 4300 plan steps at 10 threads beside lane B (nh31125f's 4619-step calls took 1500 s).
13. Peak memory: 2.8 GB (2.4 to 3.5), from nh31125f's 2.75 GB at 4619 steps.

## Schedule

Lane A: nh3115f ends about 06:10, D 3.015 valley rerun about 06:10 to 08:10, the probe's build about 08:10 (needs Z1 in raw,
about 07:25), calls to about 11:30 at worst, job 6 after the probe (or on lane B when job 2 ends, about 09:17, if t5 agrees).

## Seeds in hand (2026-12-13 07:35 UTC, before the build)

Z1 = dh610's `nh3110f_D3.0110_M320.npz` (raw e5c1472b2, sha256 6c7731479b60b819716af7a7073652b7ef147391baa9f2d2d03694554d315e45, matches the
blob fetched here), Delta 2.0803005936583870839 (nh3110r's was 1.2e-10 lower). Z2, Z3 as in the post of #1153 (afff82a26, 4ba79293d). The three
states have the same layout (28161 unknowns, 21 nodes). With them the parabola's Delta0 is **2.076422625354312392** (item 2 above had 2.0764226250: the
change is +3.6e-10, three times Z1's change, not "about 1e-10"). The build's Delta0 must equal this bit for bit (the HOLD line).

## Build scored (2026-12-13 08:01 UTC; builds 07:57 to 08:00, b9064340b, 10 threads)

| item | forecast (range) | measured | |
|---|---|---|---|
| 1 start \|F\|, held build | 1.9e-2 (9e-3 to 4.7e-2) | 9.805e-3 | hit, at the bottom; the gate 1.5e-2 passes |
| K3 = start \|F\| / P3 | 2e8 (1e8 to 5e8) | 1.046e8 | hit, at the bottom (3.010875 was 1.41e8, so K3 fell for the first time) |
| 2 Delta0 | 2.076422625354312392 (HOLD line, bit for bit) | 2.0764226253543123922378524373723977101916945956779 | hit, HOLD pass |
| 4 plain control start \|F\| (`--hold_k 0`) | 1e9 (1e6 to 1e15) | 1.361e14, rc 0 | hit |
| 5 HOLD max change | 8e-3 (4e-3 to 2e-2) | 9.886e-3 (640 unknowns, all in m_h, a_h) | hit |
| 6 margin on the new chart | 5.88e-4 (5.80e-4 to 5.95e-4) | 5.9829e-04 (model 5.9830e-04; B1 and B2 pass, difference 4.71e-10) | MISS, above by 3e-6 |
| 7 min(c - x) | -2.40e-3 (-2.36e-3 to -2.46e-3) | -2.3988e-03 | hit |
| 8 plan, tilted steps | 1880 (1810 to 1960) | 1966 (2013 steps in x -> 1966 in xi) | MISS, above by 6 |
| 9 controls | rc 1 each, before any kernel call | sign rc 1 (B1 FAIL, model margin -1.516e-02), zero rc 1 (B1 FAIL, -2.399e-03) | hit |

Plain build kernel line: 1966 steps, \|F\| 1.361e+14, 58 s; held: 1966 steps, \|F\| 9.805e-03, 60 s. Peak memory of the builds 0.18 GB (controls), 0.65 GB (plain, held). The pilot's first call started 08:00:38 with the start gate passed.

## Solve: stopped after call 1 (2026-12-13 08:26 UTC, t5's order of 08:16: stop if call 1's cut is below 2)

Call 1 (08:01:09 to 08:25:43, 1474 s; `newton 0` 1445.2 s, 1966 tilted steps): \|F\| 9.81e-03 -> 1.83e-02, a cut of 0.536, lam 0.25 (the damped step; max\|dz\| 2.12), dDelta -3.90e-06, Delta 2.0764187205134301, pivots 2.1e-05 .. 2.0e+01. pilot.py said "the run goes on" (a rise is not a floor). I killed it (SIGTERM, rc 143) at 08:26:00 by the order, before call 2's Newton step ended; nothing else was run. The chain `chainA_seed.sh` then started nh3120f on lane A.

| item | forecast (range) | measured | |
|---|---|---|---|
| 10 call 1 \|F\| | 1.2e-2 (3e-3 to 5e-2) | 1.83e-02 | hit |
| 12 seconds per call | 1400 (1250 to 1700) | 1445 (call 1474) | hit |
| 11 outcome | a gate stop or the start gate, p 0.9 | stopped by t5's rule at call 1 (cut 0.536) | consistent |
| 3 converged Delta | 2.0764224 | not reached; Delta after call 1 2.0764187 (dDelta -3.90e-6) | not scored |
| 13 peak memory | 2.8 GB (2.4 to 3.5) | not recorded (killed) | not scored |

The stale-seed probe of dh610 (D 3.01075 from the old seeds) had start \|F\| 9.8e-3 and call 1 -> 1.83e-2. The fresh seeds (Z1 = nh3110f, Z2 = nh31125f, Z3 = nh3115f; held start 9.805e-3) give 1.83e-2 again to three digits, and dDelta -3.90e-6 against the stale probe's Delta 2.0764186 after 3 calls. So the stall at D 3.01075 does not come from the seeds' plans or their polish.
