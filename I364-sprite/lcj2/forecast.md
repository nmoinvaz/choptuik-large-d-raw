# Forecast (written 2026-12-23 03:42 UTC, before any M = 3 full-mode Z_B scan; one pilot closure at ln n = 100, Z_B = 0.0035 was already running)

Inputs read: B3_scope 14.1 (full-mode bound closes from ln n = 180 at kappa_1 = 0.6, i.e. rho_max = 0.0035; M = 1: 62, 0.0101 to 0.0108),
HJ_scope 3.3, 3.7 (M = 1 LC closes to Z_B in (0.0095, 0.0101) at ln n = 45, fails at 0.0101 on "c lower bound"; Z_B is nearly
independent of ln n: 14 to 73.89 all close at 0.0085), B_chain 16.4, 17.4 (theta_J 0.176, 0.188, 0.191, 0.194, 0.197 at Z_B
0.0085, 0.0089, 0.0090, 0.0091, 0.0092), B3_scope 11.7 (ln n0(3), lever (a): r 85.5, 73.5, 65.8 at u* 0.0081, 0.0101, 0.0125;
inv 84.8, 62.5, 42.3 at 0.0081, 0.0125, 0.0275).

Reasoning. In full mode rho_max enters the closure through N_F = (1 - 1/n0)/(rho_max q_F) and g_F (n-free once n0 is large). So the
closing Z_B should depend on ln n only through the n-terms that are already negligible at ln n = 66. B8 closes at M = 3 at
rho_max 0.0035 and at M = 1 at 0.0101 to 0.0108; M = 1's LC limit is 0.0095 to 0.0101, 0.93 of B8's. By that ratio M = 3's LC limit is
0.0032 to 0.0033.

| quantity | forecast | bar (a miss is outside) |
|---|---|---|
| largest closing Z_B at ln n = 66 (uniq box, 'closes' only, no --lip) | 0.0032 | 0.0027 to 0.0037 |
| same at ln n = 100 | 0.0033 | 0.0028 to 0.0038 |
| same at ln n = 180 | 0.0033 | 0.0029 to 0.0038 |
| spread of the three | below 5 % | |
| Lipschitz theta of LC at the largest Z_B (ln n = 100) | 0.9 to 0.97 certified (M = 1: 0.74 at 0.0085, 0.79 at 0.0089; close to 1 at the limit) | closes with --lip: 60 % |
| Lemma J(3) theta at u* = Z_B (largest closing) | 0.15 | 0.03 to 0.6; fails if hH >= 1/2 (then the kernel decay is lost) |
| theta_0 of Lemma J(3) | 1e-4 | below 1e-2 |
| u* usable by Lemma J(3) | about 0.0032 | below B(3)'s best rows (0.0125 reading r; 0.0275 to 0.035 reading inv) by a factor 4 to 10 |
| ln n0(3) with u* = 0.0032 (n0_levers, margin calibrated, f = 1) | 175 (150 to 200) | |
| beside the uncapped | 66 to 70 (r), 43 to 45 (inv, floor 65) | |

So the expected answer to the task's question is: Lemma J as written does not reach any u* that Theorem B(3) uses. The cap costs
about +105 in ln n0 for reading r and +110 for reading inv: ln n0(3) is then set by the 1/(2u*) term, near the full-mode closing
of B8 itself (180), not by B7.

Step 5 forecast (written now, to be scored): Route 1's main inequality at M = 1, u* = 0.0092 passes (the jump on the real
segment is carried by the linearized inner equation; the exact flow of B_chain 17 gives the label to 0.0857); at M = 3,
u* = 0.0125 it also passes in double precision for the linear part, and the term that costs is the O(1/n) forcing against the
kernel e^{-(1/(2z) - 1/(2u))} only if z is not small. I expect no failure of the linear part; the open items are hypotheses
(lemma S past 0.0094, B5(1)'s crude ball), not the inequality.

Times: LC full closure at M = 3: unknown, between 4 and 30 min per run (arc: up to 15 min). Bisection over three ln n: 3 x 6 runs, 4 at a time.

# Scored (written 2026-12-23 05:20 UTC)

| item | forecast | measured | verdict |
|---|---|---|---|
| largest closing Z_B at ln n = 66, 100, 180 | 0.0032, 0.0033, 0.0033 (bars 0.0027 to 0.0037 / 0.0038) | 0.003495 at all three (closure and Lipschitz), fails at 0.0035 | inside the bars, 6 % above the point values |
| spread over the three ln n | below 5 % | none: h, d0 and the failure's last change equal to 9 digits | right |
| LC Lipschitz theta at the largest Z_B | 0.9 to 0.97 | 0.9098 (0.0033), 0.9674 (0.00345), 0.9821 (0.00348), 0.9907 (0.003495) | in range up to 0.00345, above 0.97 near the limit |
| Lemma J(3) theta | 0.15 (0.03 to 0.6) | 0.1674 | right |
| theta_0 | 1e-4 (below 1e-2) | 2.03e-4 | right |
| u* usable | about 0.0032 | 0.00349 | right |
| ln n0(3) with the cap | 175 (150 to 200) | 168.0 (r, f = 1), 167.8 (inv); 174.2 at f = f1 | inside; the point is 7 above |
| step 5: main inequality passes at both points | passes | passes (sigma_min(I + R) 1.008 and 0.889) | right |
| not forecast | | lemma S(3) caps u* at 0.0056 (r_p <= 0.110) | new |
| time of one full-mode closure at M = 3 | 4 to 30 min | 2.5 min at Z_B 0.0030 (43 iterations), 11 min at 0.00345 to 0.003495 (176 to 200), 14 min where it fails (200 iterations); `lip` adds 2 min | inside |
