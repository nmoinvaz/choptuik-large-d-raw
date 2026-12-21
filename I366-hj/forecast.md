# Forecast for solver/proof/hj_probe.py (written before any run; times from `date -u`)

Segment (analytic, u* = 0.0081): x*/n^0.3 = u*^(1/2) n^0.2
- ln n 45:    n^0.3 = 7.3e5,  x* = 5.3e8,  ratio 7.3e2
- ln n 50:    n^0.3 = 3.3e6,  x* = 6.5e9,  ratio 2.0e3
- ln n 73.89: n^0.3 = 4.2e9,  x* = 1.0e15, ratio 2.4e5

Route 2 (full-mode Lemma LC + Lemma J, Z_B pinned at 0.0085 by kappa1 = 0.6 L/73.89, same code, GeoLC kappa1 patched):
- closes at 45 and 50 (probability 0.75; the failure mode would be "c lower bound" as at 58 with kappa1 = 0.6)
- h_F within x1.3 of the 73.89 record (h_S,F = 4.12e7); d0 = 3.59e6 to the printed digits
- Lemma LC Lipschitz theta = 0.7355 +- 0.005; Lemma J theta = 0.1759 +- 0.002 (the F-band entries depend on rho_max, not on n0)
- time: closure about 90 s, with --lip about 220 s, Lemma J about 60 s, per ln n0, one process each

Series-state quantities at x* (independent of the bound algebra; certified value at 73.89 from b8m_lcj.json):
- ||Lambda^-1(x*)||: 8e-3 to 9.3e-3 (certified 9.533e-3), same at 45, 50, 73.89 to 3 digits
- |Phi^-(x*)|: 0.5 to 2.0 (certified 2.000)
- hH: 0.03 to 0.108 (certified 0.108)

Remainder membership, K' = 8 proxy for the true remainder over K = 4 (|R_j| / (h_j,F w)), along (n^0.3, x*]:
- every ratio below 1e-3 and above 1e-9 (h is a bound with large safety factors); largest at x*

B5(1) route, W (outer K' = 8 minus inner series) in B5's variables against the certified x_j m_j / n (x_Phi = 9.2e4):
- |W_Phi| / (x_Phi |z| / n) about 8e-4 (76.56 eps z against 9.2e4 eps z), below 2e-3 on the whole segment
- ln n changes it by under 1%

Mutations (each must exit non-zero): --mutate=ustar (u* = 0.0090 above Z_B), --mutate=scale (Lambda^-1 x 100 against the certificate),
--mutate=member (remainder x 1e6 leaves K_h), --mutate=Kswap (K' = 4 so the proxy remainder is 0 against a planted nonzero order-5 term).

## Scoring of the first runs (written after route2 L45 and L50 finished, before the extra rows below)
- route 2 closes at 45 and 50: HIT (P 0.75). h_F within x1.3: HIT (identical to 7 digits), d0 3.586e6: HIT.
- Lemma LC Lipschitz theta 0.7355 +- 0.005: HIT (0.73547). Lemma J theta 0.1759 +- 0.002: HIT (0.17593 at both).
- series data at x*: Linv 7.96e-3 (forecast 8e-3 to 9.3e-3): MISS by 0.5%; Phim 0.694 (0.5 to 2.0): HIT; hH 0.0905 (0.03 to 0.108): HIT.
- remainder membership (forecast 1e-9 to 1e-3): MISS: 1.5e-3 (V), 4.3e-3 (S), 4.0e-2 (b), 5.1e-3 (c).
- B5 slack Phi (forecast about 8e-4, below 2e-3): MISS: 1.9e-3 to 2.1e-3 (I used the leading-data x_Phi = 3.98e4, not 9.2e4).

## Extra rows (forecast written before they run)
Route 2 closure only (--nolip --noj), pinned Z_B = 0.0085, at ln n0 = 40, 30, 20: closes at all three (P 0.6; the near
regions closed in arc mode down to 14; the risk is a term whose n-exponent makes F depend on n0).
Pinned Z_B = 0.012 and 0.04 at ln n0 = 45: both fail on "c lower bound" (P 0.8; full mode failed at rho_max = 0.0108 with kappa1 = 0.6).
forecast: B5(1) at n0exp=45 keeps Lambda 0.9664 (+-0.001) and the super-solution x_Phi within 1%, since the eps-part ell scales with t0 and is 1e-14 (P 0.8)
invariance forecast: route2 at 73.89 (kappa1 = 0.6 exactly) reproduces b8m_lc_K4.log's record (hyp, ratio, lip theta) bit for bit apart from time, and Lemma J theta 1.7593e-01 (P 0.9)
pinned Z_B rows at ln n0 = 45, closure only: 0.0101 closes (P 0.8), 0.0105 closes (P 0.5), 0.011 fails on c lower bound (P 0.7); (the B8 scan closed at 0.01013 and failed at 0.0108)
pinned Z_B rows 0.0090 (closes, P 0.6) and 0.0095 (fails, P 0.6); outcome of 0.0101, 0.0105, 0.011: all three FAIL (c lower bound) - 0.0101 was a miss (forecast P 0.8 closes)
outcome: 0.0090 closes (hit), 0.0095 closes (MISS, forecast fails P 0.6); limit of LC closure at ln n0 = 45 is in (0.0095, 0.0101)
B5 padding test: b5_bounds.run with rhoW = 1e6 (x_Phi 9e4 fits under it) at n0exp 50 and 45: contraction True with Lambda within 0.005 of 0.9664 (P 0.65)
outcome: rhoW=1e6 gives ok True at n0exp 50 (Lambda 0.96636) and 45 (0.96637): HIT
