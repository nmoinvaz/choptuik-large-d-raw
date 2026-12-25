# Forecast, 361s3 (written 2026-12-24 before the first seeded solve)

Step 1 pilot: solution 1 at D 46, M 13, J 60, a 0.07, L = 3 powers of the recursion as data.
- Expect: |R| after the homotopy about 1e-3 to 1e-1, Newton to < 1e-10 in under 10 steps, Delta within 5e-9 of conv_v's own state (1.8580737952).
- Wrong if: Newton ends on another solution (A not 2.7693) or stalls above 1e-8.
- Cost: a res with tangent at M 13, J 60 takes about 10 s on the loaded host (load 26), so the pilot takes about 5 to 10 min.

Step 2 (solution 3 at D 46): expect L = 2 or 3 to be enough if the stored row is good to 1e-4; expect failure with the short states (3_D46 is 7e-9 off in Delta).

## Scored at 13:50 UTC
Step 1 pilot (known/D46, M 13, J 60, a 0.07, L 3): |R| after the homotopy 1.0e-4 (forecast 1e-3 to 1e-1: better), Newton 3 iterations to 1.2e-14, Delta 1.8580737952 equal to conv_v's state (forecast: within 5e-9: met), 415 s.
Step 2 as forecast failed at M 13, J 60 (solutions 2 and 3 stalled at |R| 6 and 850): the forecast "L = 2 or 3 is enough" was wrong at that size. Starting at M 7, J 30 and lifting along M 9:40, 11:60, 13:80, 15:100 converged each time; a = 0.06 (solution 2) and 0.05 (solutions 3, 4; 0.04 failed for solution 4).

## Forecast 13:50: the walks of solution 3 (M 11, J 60, a 0.05) from D 46 to D = infinity
- Expect 8 to 15 points, each 1 to 3 min, in all about 30 min. Delta falls from 1.8609 at D 46 toward 1.385 (the limit at full M; at M 11 the value at D = infinity is off by up to 1e-3).
- Wrong if: a step fails below 1e-4 of e, or Delta at e = 0 is not within 1e-2 of 1.3852986 at M 11.

## Scored 14:10: solution 3 walk (M 13, J 80, a 0.05, D 46 to infinity)
11 min for 8 points (forecast 30 min, 8 to 15 points: faster). Delta at D = infinity 1.3853413076 against the limit 1.3852986 (+4.3e-5; forecast: within 1e-2 at M 11: met, at M 13 J 80), w/w_inf 1.186634 against 1.186670. No step failed.
Solution 5 at D 46 does not start from a = 0.05 to 0.08 at M 9: |R| stays at 0.01 to 1e4. a = 0.04 gets |R| to 6e-3. (Not forecast.)

## Forecast 14:10: ladders of solution 3 at D infinity, 46, 250, 1291 (conv_ladder.py run, 17:100, 21:100, 21:140, one after another)
- About 15 min each at 4 threads, 1 h in all. Change by M of Delta 1e-6 to 1e-5 at M 17 to 21, change by J below 1e-8. Difference from the full solve 1e-6 or less at D 46, 250, 1291 (no full solve of solution 3 at 1291 exists, so none there).
- Wrong if: any |R| above 1e-10, or the difference from the full solve at D 250 above 1e-5 at M 21.

## Scored 15:32: solution 5 at D 46 (a 0.04, a lift ladder that goes on past stalled steps, conv_seed.py --go=1)
Solution 5 starts only from a = 0.04 (M 9 and 11 stall at |R| 8e-2 and 1.4e-1, M 13 on converges to 4e-14). Delta 1.9009377 (13, 60), 1.9081547 (15, 70), 1.9054409 (17, 80), 1.9026359 (21, 100), 1.9025205 (25, 120); full solve 1.902511966 (brief), so 8.5e-6 above at M 25.

## Forecast 15:32: solution 4 walk, D 46 to infinity (M 17, J 100, a 0.05, stops 140, 250, 1000, 1291)
- 9 points, 6 to 10 min each in the present load (34): 1 to 1.5 h. Delta at D = infinity within 1e-3 of 1.2986141 (the state at M 17 is 1.5e-4 off at D 46). Wrong if any point needs a step below 1e-3 in e, or |R| above 1e-10.

## Forecast 15:42: solution 5 walk, D 46 to infinity (M 17, J 80, a 0.04, stops 105, 140, 250, 1000, 1291)
- Like solution 4: 1 to 1.5 h. Delta at D = infinity within 5e-3 of 1.22822 at M 17 (the state is 3e-3 off at D 46). Wrong if |R| above 1e-10 or a step failure below 1e-3 in e.

## Scored 17:05: solution 5 walk (M 17, J 80, a 0.04): 12 points in 69 min (forecast 1 to 1.5 h: met). Delta at D = infinity 1.2282163 (limit 1.22822, 3.7e-6 off: within the forecast 5e-3), w/w_inf 1.338440 (limit 1.33838, 6e-5 off). |R| at most 8.0e-12, no step failure after the first (D 60.67 try at the first step). Solution 4 walk: slower, D 250 reached at 16:35 with |R| 5.0e-11 (2.2e-12 at D 140).

## Forecast 17:06: ladders of solution 5 at D infinity, 250, 46, 1291 (21:100, 25:100, 25:140), two chains of two
- 35 to 60 min per D, 2 h in all if the load stays near 25. Change by M (21 to 25) 1e-5 to 1e-4, change by J below 1e-7, difference from the full solve (D 46, 250 and the limit have references) at most 1e-4 at M 25. Wrong if |R| is above 1e-10 anywhere, or a difference from the full solve at D 46 exceeds 1e-4.

## Scored 18:20: solution 4 walk at M 17, J 100 (a 0.05): slower than forecast. D 140 (2.2e-12) and D 250 (5.0e-11) in 16 min each, then the step to D 332.67 took 44 min at |R| 2.8e-10 (ulp floor above that /10, accepted by the floor rule; max|x| 1.2e3 at D 250). Not on the way to D = infinity in the time left. Forecast of 1 to 1.5 h for 9 points: missed (3 hours, 5 points).
## Forecast 18:20: solution 4 walk cut to M 13, J 80 from the D 250 state (conv_walk.py --M=13 --J=80, stops 1000, 1291, then infinity)
- 4 points at about 8 min each, 30 to 40 min. Delta at D = infinity within 3e-3 of 1.2986141. The M 17 ladder at D = infinity follows from it (lifts 17:100, 21:100, 21:140).

## Scored 18:52: solution 4 walk at M 13, J 80 (a 0.05, from the D 250 state of M 17): 5 points in 33 min (forecast 30 to 40: met). Delta at D = infinity 1.2985806 (limit 1.2986141: 3.3e-5 off, within the forecast 3e-3), w/w_inf 1.265916 (limit 1.265883). |R| 2e-11 at D 333 to 7.1e-10 at infinity, every point accepted by the ulp-floor rule and not by 1e-10.
## Forecast 18:52: ladders of solution 4 at D infinity (13:100 to 21:120), D 46 and D 250 (17:100, 21:100, 21:120), one chain
- 30 to 50 min per D, so done about 21:00. Change by M (17 to 21) 1e-5 to 1e-4 at D 46 (the state at M 17 is 1.5e-4 off the full solve), difference from the full solve at D 46 below 1e-4 at M 21. Wrong if a point is above both |R| limits or the D 46 difference is above 1e-4.

## Scored 19:55: sol 4 ladders. D inf (13:100, 17:100, 21:100): Delta 1.298580626, 1.298605426, 1.298614156 against limit 1.2986141: 5.6e-8 off at M 21; |R| 5.9e-9, 7.3e-8, 1.4e-6, every one inside 10 ulp floors (6e-7 at M 21), so the float64 floor is the limit. D 46: 1.878490110 at M 21 against the full 1.87849943911: -9.3e-6 (forecast below 1e-4: met). The J lift at D 250 (21:120) ended at |R| 5.3e-8 (floor 6.1e-10): newton stops on its step in omega. Forecast of 30 to 50 min per D: D 46 took 15 min, D 250 38 min. Not met in the sense that J lifts needed a repeat of Newton.
## Forecast 19:56: lifts redone with repeated Newton: sol 4 D 250 21:120 and sol 5 D inf 21:100, 25:100, 25:120 (raw5c.csv)
- Each repeated Newton brings |R| below 10 ulp floors in at most 4 repeats; Delta moves less than 1e-11 from the J 100 value. 5 to 12 min for the J lift, 30 min for the D inf ladder.

## Forecast 20:50: walk controls on solution 5 (M 17, J 80) from the D 250 state to D 260, 2 threads each
- plain and --mutate=planted both reach D 260 with Delta equal to 1e-9 (planted takes more tries, so more time: 4 to 10 min against 3 to 6). Then with --tol=1e-16 --floor=0 the plain walk exits non-zero (no point is accepted) and --mutate=dropR exits 0 with R above 1e-16 in walk.csv.
