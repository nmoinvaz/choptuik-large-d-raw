# for_s8: states of solution 8 for the new session (t4d, 26 Dec 2026)

All states are conv_v.py npz (+ the solver's .txt), M 25 J 210, a 0.02957 (re-expanded from the native a at inf, at M 17 J 130 in steps from D = inf), unless noted.
Delta is conv_v.py's, from the stored state. Built with FAST (-DFL=4 -DIL=2) of 9481945fd; D 74 and D 56 with the same build, those after 02:10 UTC with the e6704cab8 stop rule.

| file | D | Delta | note |
|---|---|---|---|
| s8_Dinf_M33_J106_a0.0205_native | inf | 1.0757193 | native a 0.0205, M 33 J 106; the only good state at inf |
| s8_Dinf_M25_J210_a0.0296_BAD_res1.5e-5 | inf | 1.0757251 | do not use: a 0.0296 at inf, conv_v residual 1.5e-5 |
| s8_D300_M25_J210 | 300 | 1.212006489 | |
| s8_D150_M25_J210 | 150 | 1.348673643 | |
| s8_D100_M25_J210 | 100 | 1.486962986 | |
| s8_D78_M25_J210 | 78 | 1.605864081 | |
| s8_D74_M25_J210 | 74 | 1.635392188 | t5's series estimate at D 74 is 1.6353921695 (M 25): the two agree to 1.9e-8 |
| s8_D65_M25_J210 | 65 | 1.715805318 | |
| s8_D56_M25_J210 | 56 | 1.823748033 | |

Also in `/home/nathan/Source/out-1326s78/ser/p8c`, `p8d`: M 25 J 210 states at D 78.1904, 72.7964, 64.0155, 57.1724, 51.6894, 50 (Delta 1.919033934 at D 50 from the M 25 J 210 walk; guess miss 1.6e-6).
`ser/p8` (M 17 J 130) are the start of the walk (D 1002, 335.333, 202, 144.857, 113.111, 92.909, 78.9, 78.2, 77.5 to 74).

## Where 8 and 7 cross (D about 76), and the test used there

8 is below 7 above D 76 and above it below D 76 (D 74: 8 1.6354, 7 1.6338). The curves of main's table cannot tell them apart within 1e-3 there, and the table has 7 only at D 74 and 83.
So the walk (`ladder_nodes.py path ... --tol=0`) takes no verdict from the table there. It takes a point when its Delta is within 0.05 of the nearest two states' Delta difference from the cubic in x = 1/(D - 2)
through the four nearest states, with steps of 0.002 in x (halved on a miss). Misses were 1.6e-7 at D 78.19, 3e-5 at D 78.9. The identity rests on that continuity from D = inf
(each step 0.002 in x), and on the end point: Delta(74) at M 25 J 210 equals t5's separately made series value 1.6353921695 to 1.9e-8 (and is 1.7e-3 from 7's 1.63381).
The first three walk points (D 1002, 335.3, 202) had no cubic yet (miss 4e-2, 7e-4, 3e-4); they agree with an earlier walk in 100 to 2000 D with smaller steps (D 202 1.278173 vs 1.278009 at M 17).
At D 502 the walk lands on 7's curve (1.194639, 7 is 1.194495): that state is in `ser/wrong_other_solutions` and was refused.
