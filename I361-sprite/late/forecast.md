# Forecast, written 2026-12-22 06:39 UTC, before any table or envelope was inspected

Quantity: c(S) = S (j0 - 1) / (nu Xlate_{nu-2}), S a bound of sum_{j >= j0} |rest_j| (or the true sum). Per-step factor f = c(nu)/c(nu-2), nu = 7, 9, 11.
Baseline (note 10.10.5): 570, 668, 727.

1. Weight (|rho_{j+1}| kept, summed): |rho_j| falls by about 0.7 per step in j at j = 2 nu (|a^1|/|a^nu| ~ j / sqrt(j^2 + nu^2 w^2/4)),
   so the sum is dominated by the first few j >= j0 and sum_j |rho_{j+1}| / j^2 ~ 2.6 rho-bar / (j0 j0). The gain is polynomial (x j0/2.6),
   not exponential. Forecast f after R1: 400 to 700 (change from baseline < 1.5x). The e^{nu w^2/8} = e^{1.8 nu} early-range factor is real, in the truth too.
   Late range starts at j ~ nu^2 w^2/4 = 3.65 nu^2 (where exp(nu^2 w^2/(4j)) <= e); for nu = 11 that is 441.
2. Envelope (q_m + E_m/(l+1)): recovers at most the measured peak/late, x5 per step, less because the ends l = 0, 1 enter at their early value.
   Forecast f after R2: 100 to 300.
3. Phases (exact P, e^P for the leading lapse): recovers part of the x4.6 per step. Forecast f after R3: 20 to 100, still above 4.36.
4. Verdict forecast: NO. In the late unit the true sum over j >= j0 already grows by more than 4.36 per step (true sup_all / sup_late: 950, 8.9e3, 1.5e5,
   3.7e6 at nu = 5..11 from 10.10.3, i.e. x9, x17, x25 per step), so no bound can pass; the named loss is the early range 2 nu <= j <~ 3.65 nu^2 where
   the weight |rho^nu_j| / |rho^{nu-2}_late| is e^{3.1} per step larger. In the unit X-bar (l = 0 amplitude, H1) the existing C^rest already falls.
Times: tables dump K = 11, J = 800: 6 to 8 min.

## Added 06:53 UTC (before the K = 13 dump; after the K = 11 ladder was read)
- K = 13, J = 800 dump (route3_late.py --dump): forecast 12 to 25 min, 1.5 GB at most; if the phys fit at order 13 gives an f error above 1e-20 of f the rows at nu = 13 are not read.
- At nu = 13 the late-unit per-step factors: TRUE rest 15 to 18, L2e 25 to 30, L0 about 750; local unit L2e 1.8 to 2.4.

## Scored 07:16 UTC (against ~/out361f/verdict_K13_J800.log and verdict_K11_J800.log)
| forecast | result | verdict |
|---|---|---|
| R1: f 400 to 700, change under 1.5x | 395, 512, 589 (1.46, 1.31, 1.23 of L0) | hit, except f(7) = 395 below the range by 1% |
| R2: f 100 to 300 | L2 178, 192, 210 | hit (L2e, not forecast, 27 to 29) |
| R3: f 20 to 100 | L3 180, 157, 138; L3m 27, 29, 26 | miss for the stated form, hit for the phased end terms (which equal L2e) |
| verdict no in the late unit; true sup_all / sup_late x9, x17, x25 | true rest 16, 17, 16 and whole 8.6, 12.7, 18.2 per step | hit |
| weight e^3.1 per step | 25.4 = e^3.23 (exact to nu = 99) | hit (close) |
| in the X-bar (l = 0) unit B9 already falls | 0.0118, 0.0117, 0.0120 per step | hit |
| K = 13 dump 12 to 25 min | 10.7 min | miss (faster) |
| nu = 13 late unit: true rest 15 to 18, L2e 25 to 30, L0 about 750; local L2e 1.8 to 2.4 | 15.2, 22.9, 758; 1.92 | hit except L2e (window caveat) |
