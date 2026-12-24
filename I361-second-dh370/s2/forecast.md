# forecast.md (#361 second solution)

Written 2026-12-24 09:57 UTC. Norms from `forecast_norms.py second61.npz` (conv.py, M 61, J 90, rho 1/32; Delta 1.49602278110).
The conv radius estimate falls with M and flattens: 0.0446 (33), 0.0420 (45), 0.0409 (61), so about 0.040. The first
solution's is 0.0693 at M 21 and closed at rho 0.0361 to 0.0391.

| rho | rho/0.040 | \|Y\| | \|c\| | \|cZ\| | last row of Y (J 90) | high-power bound J 90 / 120 | high-harmonic bound M2 101 / 121 |
|---|---|---|---|---|---|---|
| 1/48 | 0.52 | 14.4 | 1.418 | 103 | 7e-27 | 0.54 / 0.40 | 0.57 / 0.48 |
| 1/44 | 0.57 | 15.6 | 1.480 | 119 | 2e-23 | 0.54 / 0.40 | 0.65 / 0.55 |
| 1/40 | 0.63 | 17.2 | 1.568 | 143 | 9e-20 | 0.55 / 0.41 | 0.80 / 0.67 |
| 1/36 | 0.69 | 19.9 | 1.700 | 187 | 1e-15 | 0.59 / 0.44 | 1.10 / 0.93 |
| 1/32 | 0.78 | 24.8 | 1.933 | 293 | 5e-11 | 0.70 / 0.52 | 1.94 / 1.63 |

Calibration on the first solution (rho 41/1024, J 50, M2 85): the formula gives 0.601 and 0.631, nk_point's own bounds
were 0.601 and 0.548. The formula is a bound without the choice of sigma, so it is up to 15% high. nk_point's Z was 0.66 there,
set by the near columns. Rule used: Z is about 1.1 times the larger of the two columns.

Weighted tail of Y in harmonic (sum over j, rho norm), mu 41, 51, 61: rho 1/48 2.8e-10, 1.1e-12, 4.6e-15;
rho 1/40 1.7e-8, 1.8e-10, 2e-12. So Mc about 65 at 1/48 (goal 1e-14) and about 90 at 1/40.

Choice: rho 1/48. Centre Jc 100, Mc 65. Block J 90, M 41 (n = 3822), M2 99.

| run | forecast time | forecast result |
|---|---|---|
| centre, rho 1/48, Jc 100 Mc 65, J 90 M 41 | 30 min, under 8 GB | \|F\| below 1e-14, Delta 1.49602278110 (within 1e-10 of conv.py's) |
| close, same | 40 min, under 12 GB | Z about 0.7 (0.6 to 0.8), CLOSES |

Written 2026-12-24 10:03 UTC. Centre stage scored: forecast 30 min under 8 GB; actual 41 s, 1.45 GB (Mc 65). Delta = 1.4960227810077376
at Mc 31, 45 and 65 alike, |F| 5.8e-18 at Mc 65 with --goal=1e-16. The gate (Delta within 1e-10, tail below 1e-8) holds.
Pilot of the closing at J 60, M 31, M2 89 (first, to measure memory and time before J 90, M 41): forecast 8 min, 5 GB, Z 0.8 to 1.2
(high-power bound at J 60 is 0.80), probably not closing.

Written 2026-12-24 10:21 UTC. Pilot rho 1/48, J 60, M 31 (forecast Z 0.8 to 1.2): DID NOT CLOSE, Z 2.2e7, |X'| 6.6e13, 250 s, 3.7 GB.
Cause (svd_block.py): the block has two singular values near 1e-14 (rho 1/48), 1.5e-10 and 2.4e-9 (1/32), unchanged by J and M.
The right vector is the omega direction on low j, the left vector sits at j 15 to 25 and falls off at high j.
The first solution shows the same at rho 1/48 (1.8e-12), so it is the rho norm, not the solution: smallest singular value
goes about as rho^23. Forecast error: my float norms do not see it. Rule from now: larger rho, and J high enough that the
left vector's row J is below s times 1e-3. Next pilot rho 1/36, J 60, M 31: forecast 5 min, Z 1e2 to 1e4 (|X'| about 1e8 to 1e9).

Written 2026-12-24 10:30 UTC. Pilot rho 1/36, J 60, M 31, M2 89 (forecast Z 1e2 to 1e4): Z 8.2e4, all in |mu| > 89; block column 16.9 at j 60
(|X'| now small enough), 320 s, 3.8 GB. So the forecast held for the ill-conditioning, and the two remaining parts are
truncations: high harmonic (float bound 1.10 at M2 101, 0.93 at M2 121, 0.80 at M2 141) and the j 60 edge (float bound 0.59 at J 90).
Next: rho 1/36, J 90, M 41, M2 141. Forecast 40 min, 7 GB, Z 0.7 to 1.5.

Written 2026-12-24 10:59 UTC. Run rho 1/36, J 90, M 41, M2 141: OOM-killed at 12 GB after 5 min (systemd MemoryMax, Matrices holds about 6 copies of 2 GB).
From t5's sprite report (hc 2026-12-24): the points that must be solved are (1) centre |F| near 1e-27 and a box (Jc, Mc) about 125 x 119, since
R must be about 1e-15 when C is about 4e12; (2) the wide term XA * exp(-g (M2 + 2 - M)) with XA = max |X'A| over all rows, where X' is large only on mu = +-1,
and landing at |mu'| = m needs shift M2 + 2 - m; (3) memory. Pilot rho 1/36 J 60 M 31: |X'| 6.2e10, |X'A| 1.25e9, R 1.8e-4 (out 5e-11, AG.e * |X'|).
Centre step: rho 1/36 block J 90 M 41, box 130 x 121, goal 1e-30. Forecast 15 min, 6 GB, |F| below 1e-27 and out below 1e-20.

Written 2026-12-24 11:35 UTC. Done since: centre rho 1/36, block J 90 M 41, box 130 x 121, |F| 5.1e-29 after 14 steps (997 s, 1.5 GB), file centre_36_big.json.
nk_point.py: (1) Matrices builds the columns in pieces of --chunk=12 powers (same bits as before on a small case: columns line identical);
(2) the wide term XA * moved(M2 + 2 - M) is replaced by the sum over harmonics m <= M of aw[m] * moved(M2 + 2 - m), aw[m] the largest |X'A| weight over the
block rows of harmonic m (first solution J 30 M 21 M2 61: |mu| > 61 column 6.89 -> 0.886).
Run: rho 1/36, J 90 M 41, M2 141, box 130 x 121. Forecast 30 min, 7 GB. Z: wide about 0.8 (float bound 0.80 at M2 141, landing weights lower it),
high-power 0.59 plus the near columns. R about out 1e-20 + AG.e * |X'| 6e10: the unknown is AG.e (rounding error of the fields). C about 1e12, so R must be below 1e-14.
Expected result: CLOSES only if AG.e < 1e-25; otherwise Z closes and R fails.

## 2026-12-24 12:14 UTC tproxy.py 90 41 61 80 130 (probe, not a closing run)
Run 36b (J 90 M 41 M2 141, dN 30) failed: Z 33.04 = err 32.4 (XA 1.25e9 * Op 486 * g4(16000)*(2 m_it+6)) and R 2.8e-12 (AG.e * |X'|; probe: AG.e 5.8e-28 at dN 80 dL 130, so R ~ 4e-17).
Prediction: componentwise err (sum_i wt_i |V_ic| times gamma) is at least 10x below XA*Op*gamma; the probe prints the ratio. Stop and rethink if the ratio is above 0.1.

## 2026-12-24 12:21 UTC tnew.py 90 41 61 80 130 (probe of the new rounding terms, M2 61 so wide is large by design)
Change: g4 dimension len(o) + N1 + 2 instead of len(jr) (nested sums, 55x), 12 ops, componentwise T_c = sum_i wt_i Pabs_ic, high and wide without the V-rounding term.
Prediction: err about gam * T = 1.6e-12 * (1.3 to 4) * 1.5e11 = 0.3 to 1; block column about err + 0.6. If err > 0.3 the float64 V is not enough at rho 1/36.

## 2026-12-24 12:38 UTC full run, ρ 1/36, J 90 M 41, M2 161, box 130 x 121, dN 80 dL 130 (unit i361s2-c)
tnew probe (M2 61): R 3.58e-17, err 0.171, block 0.355, high 0.652, zw 0.193 (the near column 38 is the M2 61 cut, gone at larger M2).
Forecast 45 min (V and its moduli chain, 19 min each at M2 141), 7 GB. Z about 0.9 from the wide column (float bound 0.70 at M2 161, plus landing and errf 0.06); R 3.6e-17, C 1.2e13: R C = 4e-4, so it closes if Z < 0.97.

## 2026-12-24 13:22 UTC RESULT of run36c: CLOSES (43 min, 7.3 GB, exit 0), code b39fa6a1a (V hash-identical at 346e01466)
Predicted 45 min / 7 GB / Z about 0.9: got 43 min / 7.3 GB / Z 0.6519 (the wide column 0.597, near 0.650, block 0.407, w 0.27). R 3.58e-17, C 1.2e13, r 2.06e-16.
Controls --mutate=shift and --mutate=inverse now run one after the other from the frozen archive of 346e01466 (unit i361s2-ctl, 2 x 43 min). Prediction: both DO NOT CLOSE (shift: R jumps by |F'| 1e-6; inverse: X' x 2.1 gives Z about 1.1+).

## 2026-12-24 14:50 UTC RESULT of the controls
shift: exit 1, R 2.89, DOES NOT CLOSE (predicted). inverse: exit 1, Z 1.9556 (block), Z + Cr 5.74, DOES NOT CLOSE (predicted Z about 1.1+; got higher because X' x 2.1 also scales the block column's own 1 - X'F' defect). Both ran in 43-45 min at 7.3-7.4 GB.
