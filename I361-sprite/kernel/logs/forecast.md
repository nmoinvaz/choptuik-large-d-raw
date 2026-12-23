# forecast (written 09:45 UTC)
Step 2 test: refined one-tail bound (c at the tail's index, slot s(l') kept) vs direct lz_eval at nu = 553, l <= 60: expect bound/direct in [1, 10]; refute if < 1 (bound invalid) or > 100 (refinement useless).
Step 2 result (09:55): refined one-tail bound / direct = 1.00 .. 1.90 at nu=553, l<=69 (inside the stated [1,10]).
Hypothesis H-B2 (10:05): B2/D' ~ nu^2 along l = 1.81 nu (from 8.6e-23 at 553 to 4.6e-22 at 1303 = nu^1.95): predicts B2/D' = 1 near nu ~ 1e14..1e15. Refuted if B2/D' at nu=1e6 is < 1e-14 or the slope in log-log is < 1.5.
H-B2 scored (10:50): B2/D' = 6.2e-23 (553), 1.96e-20 (1e4), 1.96e-16 (1e6), 1.96e-12 (1e8): exactly nu^2 (x100 nu -> x1e4). Crosses 1 at nu ~ 2.3e14. Confirmed: Lemma Z as formulated (two-or-more part with W^n) cannot hold for every nu. B0+B1 plan: refined kernels + envelope induction.
## 10:20 UTC (date -u 10:07?) direct diagonal run
Run: --lz_level exf99_2910.pkl 1437 1.81 9/10 35/1000 13/10 99 (nu = 1437, l < 2601, one process nice 10). Forecast: 15-30 min; max (B0+B1+B2)/D' about 0.2 (1.9x below my relaxed B1 bound 0.2906, which is a bound for l >= 2598 only); refuted if > 0.2906 (the relaxed bound would then not dominate) or if the max is at l < 2598 above 0.5.
10:05 forecast: --exact_fast 21 6000 (N0=21 table to l=6000) ~2-5 min; then tk_build N0=21 Lk=5900 ~1 min; envelope gate on (1001, 5900) must pass (worst ratio < 1) -- refuted if any sequence exceeds its envelope.
## 10:12 direct checks of the diagonal (2 processes)
(a) --tk_second tk2890.pkl ... 1501 direct (N0=99 table, direct lz_eval at L0 = 2717): forecast 5 min; direct B1/D' ~ 0.14 (refined 0.277 / 1.9), refuted if direct > 0.277 (bound invalid) or < 0.07 (bound loses > 4).
(b) same with the N0=21 table (exf21_6000.pkl, tk21_5900.pkl) at nu = 3001, L0 = 5432: forecast 15-25 min; direct <= refined <= 3 direct.
## Scores (11:55 UTC)
- direct nu=1437 diagonal run: forecast 15-30 min, max about 0.2 at l near 2600: took about 4 min, max (B0+B1+B2)/D' = 0.21 at l = 1663 (not on the diagonal); direct B1/D' at the diagonal nu = 1501 is 0.19986, the forecast 0.14 was low by 1.4 (refined bound / direct = 1.386, not 1.9). Not refuted: bound >= direct.
- N0 = 21 table to 6000: forecast 2-5 min, 108 s. Envelope gate to 5900: passed (worst 0.935).
- nu = 3001, N0 = 21, direct: forecast direct <= refined <= 3 direct: 0.098987 <= 0.13710 <= 0.2970. Passed. It needed about 25 min of CPU; the sprite sleeps between my commands, so wall time was longer.
- Step 2 forecast "derived envelopes within 10x of the table's worst": refuted for E, G, R, Gb (3e3 to 1e4 above); true for H (1.08), Sa (1.2), kSL, bS, GbSa (3.5). The loose ones enter only the j' > 1200 tail, which has 10^593 of room.
