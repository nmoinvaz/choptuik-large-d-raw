# Forecasts, order (k14), written 2026-12-11 22:25 UTC before any start (queued behind I1231-mm5f D 3.11875)

Inputs: D 3.6 M 192 = I1231-macm3e `states/lift1231e_D3.6000_M192.npz` (blob b8c176c38), D 3.25 M 320 = I1231-dh170
`states/lift1231_D3.2500_M320.npz` (blob b0588163f). Both are the `source` of the table rows (raw_sources.csv:
macm3e and dh170 folders, `out/lift_D*_points.jsonl` pass 2 row); `cmp` of each copy against `git show origin/main:<path>` is
identical. Same recipe and build as I1231-mm5f (main b9993291, 8 threads a lane, two lanes at once, 16 of 18 cores).

Model for a call's time: proportional to steps x L^2 (checked: D 3.25 M 256 -> 320 on dh170 gives 2.8 against a measured 3.1;
M 512 here gives 2000 s a call with two lanes, 1700 s alone, 1510 steps, L 40961).

| | D 3.6, M 192 -> 256 | D 3.25, M 320 -> 384 |
|---|---|---|
| L | 17409 | 26113 |
| steps pass 1 / pass 2 | 840 / 390 (D 3.25's M 256 plan) | 1400 / 1000 |
| start \|F\| (pass 1) | 1e-8 (3e-9 .. 1e-7) | 1e-9 (3e-10 .. 3e-9) |
| call time pass 1 / pass 2 | 170 s / 95 s | 640 s / 540 s |
| calls pass 1 / pass 2 | 3 / 3 (2-4) | 2-3 / 3-4 |
| pass 1 / pass 2 wall | 500 s / 290 s | 1600 s / 1900 s |
| timing step | 100 s | 550 s |
| lift total | 900 s (600 - 1500) | 4000 s (3000 - 5500) |
| \|F\| at the end of pass 2 | 1e-27 (3e-28 .. 5e-27) | 2e-28 (5e-29 .. 1e-27) |
| Delta(new M) - Delta(old M) | 1e-19 (1e-20 .. 1e-18), sign not forecast | -2e-20 (2e-21 .. 2e-19), sign as the 320 change (-1.6e-18) |
| peak RSS a lane | 1 GB | 2.5 GB |

Delta shift: at D 3.1125 the 384 -> 512 change was 1/807 of the 320 -> 384 change (-6.8e-19 against -5.5e-16), 64 -> 128 in M
past the table's old row. D 3.25 stays on the same law at 1/80 of its last change (1.6e-18), D 3.6 at 1/30 (3.3e-18).
The factor is lower for D 3.6 because its step 192 -> 256 starts at the old row's centre M 176 and spans 48 to its own, against
the 96 of the D 3.1125 pair.

Floor stop: pass 2 ends by the floor rule at |F| below 1e-25 and not falling, as at D 3.6 M 192 (3e-27) and D 3.25 M 320 (9.5e-29). P(floor stop) 80%; else Newton ends on its own at |F| < 1e-28.

## Pilot criterion: |F| falls at least 1e4 in call 1 (t5)
The criterion is a coin flip on earlier lifts of these two points. Call 1 of their previous lifts, F0 -> F1 (reduction):
D 3.1125 M 512: 7.6e-10 -> 9.7e-15 (7.8e4); D 3.25 M 320: 1.1e-9 -> 2.1e-13 (5.1e3); D 3.6 M 192: 2.6e-9 -> 3.4e-13 (7.6e3);
D 3.25 M 256 from the lowDhm start: 1.5e-7 -> 4.4e-14 (3.5e6). Newton is quadratic: F1 = c F0^2 with c = 1.7e4, 1.8e5, 5.1e4, 2e3;
so a reduction of 1e4 needs F0 below 1/(1e4 c), i.e. 0.6e-9 to 5e-9 for c = 2e5 .. 2e4. My forecasts: D 3.6 call 1 reduction 3e3
(1e3 .. 3e4), P(>= 1e4) 30%; D 3.25 call 1 reduction 1e4 (2e3 .. 1e5), P(>= 1e4) 50%. If a pilot call falls short, I stop that
point and report, as asked; the rule then fires on a quadratic Newton step that is working, not on a floor.
Cap 8 h each (`lowd_lift.sh` per-M alarm 28800 s). AGENTS.md floor rule applies to every Newton call.

## D 3.6 M 192 -> 256: stopped by pilot clause 1, 2026-12-11 23:02 UTC (319 s)
Rule in force (t5, 22:58 UTC): stop if call 1 cuts |F| by less than 1e3, or call 2 cuts by less than call 1 while it ends above 1e-17.
L 15361 (60 M + 1; my table had 17409 from D 3.25 M 256), steps 740 (forecast 840), start |F| 2.3e-9 (forecast 1e-8, inside the range).

| call | \|F\| at its start | lam | \|dz\| | time |
|---|---|---|---|---|
| 1 | 2.31e-09 | 0.5 | 2.95e-07 | 124.6 s |
| 2 | 1.33e-09 | 0.5 | 7.52e-07 | 158.7 s |
| 3 | started, killed (SIGTERM, pid 60775) | | | |

Call 1 cut |F| by 1.7 (forecast 3e3), against 7.6e3 at M 192 from M 160 with lam 1. The step was damped in both calls and call 2's |dz| is
2.5x call 1's, so Newton is not in its quadratic phase. The lane's own log ends "failed, rc 143". `states/` holds nothing for it.
