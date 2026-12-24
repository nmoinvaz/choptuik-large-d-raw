# Forecasts, task "second program toward smaller D" (#361), macm3

Started 2026-12-24 15:44 UTC. Times UTC. Cap 01:44 on 2026-12-25.

## F0, before any run (linear extrapolation of the four stored intervals on [0, 1/2000])

Source: out-361box2/box/interval_{0..3}_of_4.json. Sizes J 60, M 51, nu1 91, L 131, rho 5/128.

| bound                    | at e=0..1/8000 | growth per 1/8000      | reaches its limit at e      |
|--------------------------|----------------|------------------------|-----------------------------|
| Z, near column (61,1)    | 0.712          | +0.013 (node +0.018)   | 1 near 2.7e-3 (D 370)       |
| Z, far in j (powers)     | 0.511          | +0.0075                | 1 near 8e-3                 |
| Z, far in mu (harmonics) | 0.156          | +0.0021                | above 1e-2                  |
| Y0                       | 8.0e-13        | flat                   | never alone                 |
| |A| (adag)               | 2.82e6         | +5%                    | enters Z2, Y0               |
| Z2                       | 1.84e9         | +10%                   | enters (1-Z)^2 > 2 Z2 Y0    |
| (1-Z)^2 > 2 Z2 Y0        | 0.083 > 0.003  |                        | fails near 2e-3 (D 500)     |
| disc: e1(2J+4) < 1       |                |                        | e_mid 6e-3 at RDISC 2e-3    |

## F1, the two probes

One interval of width 1/8000 ending at e = 1/1000 and at e = 1/300, each with its own centre of degree 5 (6 nodes).

- Time: a centre 7 to 10 min (1 thread), an interval 5 to 10 min (load on the machine is above its cores).
- e = 1/1000: closes. Z 0.80 to 0.83, Y0 8e-13, Z2 3 to 4e9.
- e = 1/300: does not close. Z near 1.03 to 1.15, far-in-j 0.70 to 0.74, disc d about 3.


## F1 result (16:03)

- Centres of degree 5: 431 s and 456 s on 1 thread, 1.6 GB.
- e = 1/1000: Z = 0.8026 at (61,1) (forecast 0.80 to 0.83: held). Y0 = 4.3e-8, all from the centre's e-interpolation
  (degree 5 is too low; the forecast 8e-13 failed). Z2 = 3.4e9 (held).
- e = 1/300: Lemma 1 does not close at the second radius rho' = (6/5) rho (contraction slope 1.6). At (11/10) rho it
  closes (diag/lemma1_p300.log).
- At (61,1) the node part is 2.5e-6: Z is block 0.374 + tail 0.427. F0's "node grows 0.018" is another column.
- Of the tail, the powers above J_w = 100 give (5/6)^40 * 157 = 0.107. A larger J_w is a cheap repair.

## F2, probes with a larger J_w (one interval each, after the L = 151 probe)

- e = 1/1000, J_w 130, ratio 6/5: Z 0.70 to 0.71; 8 to 10 min; under 11 GB.
- e = 1/300, J_w 160, ratio 11/10: Z 0.90 to 1.0; 10 to 15 min; under 13 GB.

## F3, centre of range 1, [1/2000, 13/10000], JC 70, degree 11 (started 16:04)

13 to 16 min on 1 thread, 1.8 GB.

## F2 result (16:13)

- e = 1/1000, J_w 130: Z = 0.6965 (forecast 0.70 to 0.71), 363 s, 7.2 GB.
- e = 1/1000, L = 151: Z unchanged at 0.8026 (node is another column; lost 4e-8 -> 2e-12).
- e = 1/300, J_w 160: stops at once, Lemma 1 on the complex disc (level 61, r = 32, d about 3).

## F4, e = 1/300 again: disc radius 1/1000, DF interpolated at degree 9, J_w 160, ratio 11/10

12 to 18 min, under 11 GB. Z 0.90 to 1.0, or the disc still stops it.

## F4 result (16:21)

Z = 1.775 at (0, 91): node 1.69. Lemma 1 closes on the smaller disc (d = 2.14). Block largest 0.54, tail largest 0.41,
far powers 0.70, far harmonics 0.09. Y0 = 8.3e-8 (low part; the probe's centre has degree 5), all part 7.1e-13.
498 s, 7.8 GB. Forecast (Z 0.90 to 1.0) missed: the node part is the truncation at L = 131 (lost 6.9e-8, times
a = 1.0e7, times the Lebesgue factor). At e = 1/1000 L = 151 brought lost from 4.3e-8 to 1.6e-12.

## Step 2: where each bound reaches 1, sizes J 60, M 51, nu1 91, rho 5/128 (from the probes above)

| bound | e = 1/1000 | e = 1/300 | reaches 1 | repair |
| --- | --- | --- | --- | --- |
| Z (61, 1), J_w 100 | 0.803 | not run | near 3e-3 (extrapolated) | larger J_w |
| Z (61, 1), J_w 130 | 0.697 | not run | near 4e-3 (extrapolated) | larger J_w, J |
| Z node (0, 91), L 131 | 0.38 | 1.69 | near 2.1e-3 | L 151 |
| far powers | 0.563 | 0.699 | near 8e-3 | J |
| far harmonics | 0.171 (J_w 100) | 0.091 | not in range | |
| Lemma 1 at rho' = 6/5 rho | closes | fails | between | ratio 11/10, larger J_w |
| Lemma 1 on the disc e_mid + 1/500 | closes | fails | between | radius 1/1000, DF degree 9 |
| Z2 | 3.4e9 | 1.6e10 | | |
| a (size of the inverse) | 3.9e6 | 1.0e7 | | |
| Y0, all part (centre cut at power 70) | 7.9e-13 | 7.1e-13 | flat | JC 80 |

(1 - Z)^2 > 2 Z2 Y0 at e = 1/300 needs Z < 0.85 with Y0 = 8e-13.

## Choice of the sizes (16:23)

Range 1, [1/2000, 13/10000]: 7 intervals, J_w 130, L 151, ratio 6/5, centre of degree 11, JC 70.
Range 2, [13/10000, 21/6250]: 17 intervals, J_w 160, L 151, ratio 11/10, disc 1/1000, DF degree 9, centre of
degree 11, JC 80.

## F5, pilot of range 1: interval 6 of 7 (started 16:23)

6 to 8 min, under 8 GB. Z 0.72 to 0.76, Y0 under 1e-12, closes.

## F6, centre of range 2 (started 16:23, beside F5)

18 to 25 min, 2.2 GB. Coefficients in e fall below 1e-20 by degree 11.

## F5 result (16:30)

Closes. Z = 0.725 at (61, 1), Y0 = 7.9e-13, Z2 = 4.04e9, r in [2.9e-12, 6.8e-11], 461 s, 7.4 GB. As forecast.

## F7, pilot of range 2: interval 16 of 17 (queued 16:31, starts about 16:55)

8 to 10 min, under 9 GB. Z 0.85 to 0.97 at (61, 1), Y0 under 1e-13 with JC 80 (Z2 about 1.6e10). It closes if
Z < 0.9. Lemma 1 closes at ratio 11/10.

## F6 result (16:47)

1461 s, 1.6 GB. Largest coefficient at degree 11: w 8.0e-21, Y 1.7e-20 (forecast below 1e-20: w yes, Y just above).

## F7 result (17:05): range 2 pilot does not close

Z = 0.9567 at (61, 1) (block 0.545, tail 0.407), Y0 = 1.97e-13 (low 1.92e-13, all 4.5e-15), Z2 = 1.64e10, 706 s with
12 probe columns (all below their bounds), 8.3 GB. (1 - Z)^2 = 1.9e-3 < 2 Z2 Y0 = 6.4e-3: it needs Y0 < 5.7e-14.

The low part is a times the slaved fields' error on low modes, E. Tests on that E (scratch runs, field errors line):

| run | interval width | E |
| --- | --- | --- |
| interval 16 of 17 | 1.2e-4 | 1.40e-21 |
| interval 33 of 34 | 6.1e-5 | 6.0e-22 |
| interval 999 of 1000 | 2.1e-6 | 2.1e-22 |
| interval 500 of 1000 | 2.1e-6 | 2.0e-22 |
| 16 of 17, centre cut at degree 9 for 7 | 1.2e-4 | 1.13e-21 |
| 16 of 17, centre harmonics cut at 101 for 111 | 1.2e-4 | 5.5e-21 |
| 16 of 17, centre harmonics cut at 91 | 1.2e-4 | 1.3e-18 |

It falls with the width to the value range 1 has (2.2e-22): the range centre's degree-11 interpolation error, whose
derivatives are largest at the ends of the range. Repair: centre of degree 13 (no program change).

## F8, centre of range 2 at degree 13 (started 17:11)

27 to 30 min, 1.7 GB.

## F9, pilot of range 2 again with it (after the queue)

Y0 about 3e-14, Z 0.957 unchanged, closes. E about 2e-22 to 4e-22.
F8 score (17:36): 24.4 min (under the forecast), peak 1.66 GB.

## F10, centre of range 3, [21/6250, 1/250] (D 252 to 299.6), written 17:55

Z at (61, 1) is 0.725 at e = 13/10000 and 0.957 at 21/6250, about 112 per unit e. At J 60 it reaches 1 near
e = 3.75e-3 (D 269). So range 3 ends at 1/250, where J 60 should give Z about 1.03, and the one repair is a larger
block. Degree 11, JC 80. It runs beside range 2 (one thread each; 1.7 GB beside 8.3 GB). Time 25 min.

## F9, range 2 again with the degree-13 centre (18:09)

The top interval with the old program closed: Z 0.9567, Y0 4.17e-14 (forecast about 3e-14), radii [1.269e-12, 2.642e-12].
After the review's edits (no number changes) every interval reruns: 17 of range 2 to about 21:00, ranges 0 and 1 to
22:10, cover and controls to 23:30. All 28 close; Z falls from 0.957 down range 2.

## Centre residual at the nodes (diag/node_residual.py, asked by t5)

Largest |F| over the nodes: range 0 1.24e-25, range 1 1.34e-25, range 2 (degree 13) 1.66e-25; with 1e-22 added to one
value it reads 7.2e-22 and exits 1. The low field errors are those of the slaved equations between nodes, which the
Newton residual on Y does not enter; raising the degree, not the residual, moved them.

## F11, range 3 = [21/6250, 1/250], D 252 to 299.6, five intervals (18:15)

Centre r3 (degree 11, JC 80): written 18:11, largest |F| at its nodes 1.82e-25.
Pilot at J 60, top interval (about 21:05): Z about 1.02 at (61, 1), does not close (Z rises about 112 per unit e).
Repair, J 72 (n = 3796, about 12 GB, about 20 min with the probe): Z about 0.91, Y0 1e-13 or less, closes with little
room. If it closes, the other four follow, each about 13 min.

## F11 score and F12, the repair (19:59)

F11 missed. J 60 and J 72 at e = 1/250 both stop after seconds: Lemma 1 does not close on the disc at level J + 1.
Its defects are tiny (diag/lemma1_r3.log); the contraction itself passes 1, being about e_r rho |Z| d with
d = 1/(1 - e1(2J + 4)) and e_r = e + the disc's radius. A larger block makes it worse.
diag/disc.py (diag/disc_r3.log): at disc radius 1/1000 it fails at e = 0.0036 for J 60 and 72; at 1/2000, J 72 closes
to 0.0036 (d 2.52, M 241) and fails at 0.00368.

The repair, tried once: J 72, disc 1/2000, [21/6250, 9/2500] (D 279.8 to 299.6), four intervals of 6e-5 (r 16.7, so the
interpolation term stays near range 2's), own centre of degree 11.
Forecast: centre 25 min. Top interval 15 min with the probe, about 12 GB: Z about 0.90, Y0 1e-13 or less, closes. Then
three more of 9 min.

## Scores (20:41)

- F10: centre r3 took 23.3 min (forecast 25), peak 1.83 GB.
- F12, centre: 13.6 min (forecast 25), peak 1.73 GB, largest |F| at its nodes 1.75e-25 (diag/node_residual_centre_r3b.log).
- F12, top interval: closes. Z 0.8445 (forecast about 0.90), Y0 1.61e-14 (forecast 1e-13 or less), Z2 1.857e10,
  r in [1.042e-13, 8.367e-12], 9.4 min with the probe (forecast 15), 11.2 GB (forecast about 12), 0 of 12 above.
- F9, reruns: ranges 0 and 1 done at 20:30 (forecast 22:10); each record equals the old program's but for the
  program's sha256, the seconds and the probe.

## F12 correction and F13, what stops at e = 1/250 (20:45)

F12's "the contraction itself passes 1" was not measured, and is wrong for J 60. The program's search tries three radii
and gives up once the contraction constant q of Lemma 1 passes about 0.92. diag/contraction.py measures q on the disc
(diag/contraction_r3.log): at disc radius 1/2000 J 60 closes to e = 1/250 (q 0.87), J 72 closes at 0.003488 (q 0.84)
and diverges at 1/250. So J 60 is stopped there by Z and only the larger block by Lemma 1.

F13, one J 60 interval at the top of range 3 (--cut=10, k = 9, disc 1/2000, centre r3): 10 min, under 9 GB, Z about 1.03
at (61, 1), does not close, exit 1.

diag/contraction_cut8.log (20:47), disc radius 1/2000, e = 0.0036, 0.00368, 0.00376: q = 0.73, 0.75, 0.78 (J 60),
0.81, 0.84, 0.88 (J 66), 0.90, 0.95, 1.00 (J 72). J 72 fails from 0.00368 on the three tries, with q still below 1.

## Scores (21:55)

- F13: Z = 1.0409 at (61, 1) (forecast about 1.03: held), 4.5 min (forecast 10), 8.2 GB, exit 1, Y0 7.0e-15. With
  0.9567 at e = 21/6250, a straight line puts Z = 1 near e = 0.0037.
- F9: covers and 12 controls done at 21:49 (forecast 23:30). 32 intervals close (28 in F9, and 4 of the repair).
