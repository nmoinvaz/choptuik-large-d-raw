# Forecast, R = 12, written 2026-12-22 09:28 UTC after 6 minutes of pilot (sectors 0 and 14 of K = 16 running)

Setup: K = 16 sectors, N = 32 arc points each (K·N = 512 = 2^9, spacing 0.147 in |x|), arcs at dx 0.15, rays at --rdx=0.25.
Pilot so far: real ray to x = 8.8, 8.7 to 12 s per point (7 to 10 residuals), one halving (S_1 left its extrapolation by 0.56 near the zero).

Time: ~12 s per point at x = 8, so about 20 s at |x| = 12. A sector is ~28 ray points + ~20 unit/ray points before 5 (cheap) + 32 arc points:
20 to 25 minutes. Four at a time, 16 sectors: four batches, 1.6 to 2 hours. (Two sectors halved more often will take longer.)

Result (from the 22 stored sigma_k, complex_amp_forecast.py, M = 3 reads about 2% lower than the all-harmonic sum at |x| = 5, so expect
the same sign and size at 12):
- sup|S_1| ≈ 9.2e5 (range 8e5 to 1.0e6 after M = 3 truncation) near arg x = -0.78 (-0.77 to -0.80).
- sup|G| ≈ 17.6 (range 15 to 20), where? the forecast's G maximum is at arg x ≈ 2.0 to 2.6 (G = e^{-kbar x} S_1 is largest on the left half).
- winding of S_1 about 0 = 1: the only zero of the 22-term Taylor polynomial of G inside |x| < 12 is x0 = 7.394 (the next ones are at
  12.12, 12.38, 12.74, ...). Soft: min|G_22| on the circle is 0.0059 (arg 0.17) against a last term of 0.026, so a zero of the true
  G at 12.1 to 12.4 is not excluded, and the winding could then be 2 to 4. e^{kbar x} has winding 0, so S_1 and G wind alike.
- junctions: F_+-3 below 1e-6 and S_1 below 1e-2 (bars of join). Expect F_+-3 ~1e-9 to 1e-8, S_1 ~1e-5 to 1e-3 (kappa 1e6, rho 1e-10).
- c_k against sigma_k: as on R = 5, from k = 5 on at 5e-3, 1e-2, 2e-2 ... (M = 3's truncation), growing with k.
- c_{-k}: below 1e-4 of sup|S_1| if there is no pole inside.

What closes the route (numerical evidence at M = 3, never proof): all 16 junctions agree (F_+-3 < 1e-6, S_1 < 1e-2), the winding is an
integer, and sup|G| <= 68 (allowed at K = 22, eps = 2.6e-3, R = 12) with the reading error (kappa rho, fit spread) not moving it past 68.
The forecast has margin 3.9 over 68, so a measured sup|G| up to 3 times the forecast still closes.
What does not close it: sup|G| > 68 (then try R = 13: allowed 481); a junction miss or a failed sector, which means a branch point,
a pole or another root of the tuning and is not a result about the bound; an unknown sup|G| (fit spread of S_1 larger than 30% where
|G| peaks); the M = 3 truncation, which at the margin of 3.9 is 2% and cannot decide it.

## Revision, 2026-12-22 09:44 UTC (before the K = 4 run has any result)

Pilot result, K = 16, sectors 0, 1, 2, 14 for 22 minutes: a tuned point costs 12 to 50 s (median ~25 s; 10 to 40 residuals) at |x| = 8 to 12,
the ray from 5 to 12 at the accepted steps of 0.1 to 0.2 takes ~28 points, ~15 minutes, so a sector of K = 16 is ~45 minutes and 16 of them
~12 process-hours (3 hours wall on 4 processes), not inside the cap. A ray costs the same whatever K is, so fewer sectors are cheaper:
K = 4, N = 128 per sector (K·N = 512, spacing 0.147): ray ~20 min + 128 arc points ~60 min = 80 to 100 minutes per sector, one batch of 4.
The 25-minute sector bound of the task cannot be met inside 4 hours. K = 16 sectors 0, 1, 2 were stopped at 22 minutes (records kept in
raw .../R12K16/killed/); sector 14 of K = 16 (ray at arg -pi/4, arc spacing 0.147) is paused (SIGSTOP) and resumed when a slot frees: its arc
points at even index coincide with those of K = 4's sector 3 grid... they do not (K = 4 sector 3 has the same 0.147 spacing); it serves as a
second path to the same circle points (a different ray, entering the arc at arg -0.785 instead of -pi/2), compared with `compare`-style
reading on the shared points.
Forecast time of the K = 4 run: 90 minutes (80 to 130), finished ~11:15 (to 11:55). Results as above (sup|S_1| 9.2e5, sup|G| 17.6, winding 1).
Real-axis pilot facts: |S_1(12)| = 3109 (fit spread 3%), S_1 passes its zero near x = 7.4 (the guard on S_1 itself, relative to its change,
halved once there; the logarithmic guard of the original code would have rejected the whole stretch).

## Revision 2, 2026-12-22 10:53 UTC (K = 4 run, 1 h 10 min in; before any junction exists)

What the first 70 minutes of the K = 4 run showed (read from the sector records, not predicted):
- Newton in the tuning stalls near |Im x| = 9.3 (rho 1e-6, cond of the 2 x 2 Jacobian 1e6, rising like e^{1.17 Im x}) with forward differences at 1e-6 of
  F_3; central differences at 1e-7 and a quadratic predictor pass 10i on both imaginary rays. A second stall, at x = -6.08 - 10.35i (arc of sector 2), is not
  passed by any setting tried: the weak singular value of the Jacobian is 6e-7 per relative change of F_3 there, below what a residual noise of 1e-13 resolves
  at the finite-difference step. The jump is smallest there (Re x < 0, matching radius 0.2).
- The fit of S_1 (late orders) has a spread above 30% of |S_1| over most of the upper half circle (|S_1| is below the other family's size there).
- Cost: 15 to 60 s per point, with ~1 point per 0.1 in |x| on the arcs. A full circle at R = 12 is ~10 process-hours in the best case.
Revised forecast: the circle will NOT close in the 4-hour cap; the junctions between sectors 0 | 1 and 1 | 2 will not exist. The partial measurements to expect:
the S_1 along the four rays and arcs reached agrees with the 22-term forecast to 1 to 2% where |x| <= 5 and to the M = 3 truncation beyond; sup |S_1| on the arc
arg -0.785 to -0.39 (sector 14 of K = 16, half step repeated) 8e5 to 1e6 at arg -0.78; sup |G| over the points where S_1 is resolved (fit spread < 30%)
stays below 20, and says nothing on the upper half circle where the forecast puts it (17.6 at arg 2.0 to 2.6). Verdict forecast: the route is neither closed nor refuted.

## Scoring, 2026-12-22 (filled at the end)

| forecast | outcome |
|---|---|
| K = 16 sector, 20 to 25 min (09:28) | 25 to 35 min for the two that did not stall (sector 15: 28 min; sector 0: 34 incl. restarts) |
| 16 sectors, 4 batches, 1.6 to 2 h (09:28), 3 h (revised 09:44) | not run to the end: sectors 14 stalled, the rest not started |
| K = 4 sector, 80 to 130 min, run ends 11:15 to 11:55 (09:44) | 3 of 4 sectors crawled or stalled at 10:30 to 10:50; stopped by hand |
| the circle will not close in the cap (10:53 revision) | right (after the 09:44 forecast said it would, in 90 min) |
| sup\|S_1\| 9.2e5 at arg -0.78 | not reached; largest measured 2.2e5 at arg -0.39 |
| sup\|G\| 17.6 at arg 2.0 to 2.6 | not reached (fit spread above 30% there) |
| winding of S_1 = 1 | not measured |
| junctions F 1e-9..1e-8, S 1e-5..1e-3 | the one junction (15\|0): F 9.1e-10, S 2.3e-3 (inside the S range's upper end) |
| c_k like R = 5, c_-k < 1e-4 | not measured |
| S_1 agrees with the forecast to M = 3's truncation | 1.000 median where the forecast is good (K = 16, 136 records; 0.76 to 1.15); 5 times off on the negative real axis past -9 |
