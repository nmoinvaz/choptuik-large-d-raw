# Forecast (written 2026-12-22 ~21:50 UTC, before computing)

Expected to work: q = 0.02 per step of nu (rate of X_nu(0)), N = 99 (table from arb run), weight w(nu) = nu^p with a small p
(0..2) to absorb the growth of the kernel's polynomial factors (|c_j| ~ nu, |2l+1+i m w| ~ m against 1/|a^nu_l| ~ 1/nu^2: nu^2
cancels, so I expect the kernel NOT to decay in nu and the induction to rest on the (0.0093/q)^(...) gain of the middle channels).
Largest linear channel: k = 2 (class A, input X = x_{nu-2}), share 0.047 at nu = 19 falling to 0.0025 at nu = 99, so its
weight is a few 1e-3 of X_nu(0) and q/0.0093 >> that: no trouble from the linear part.
First inequality I expect to fail: the l-shape. X_nu(l)/X_nu(0) is not a single shape phi: the lapse g^(k)_i has a 1/(2i)
and the convolution in l couples shapes of different orders, so a product ansatz C q^n w(nu) phi(l) fails at the first order
of the middle channels unless phi is itself a supersolution of a l-recursion (not just a scalar). If it closes I expect it only
for q >= ~0.015, and H1 to need the lower-order E_k (the tuned constants), not a free late bound: the homogeneous solution
T^nu is the same size as the tuned one (rho -> positive limit), so |x_{nu,L0}| cannot come from the plain recursion alone.
Time: ~2.5 h of the 3 h. Verdict forecast: step 2 (closure for nu > 99) closes only if a scalar supersolution exists;
H1 above nu = 17 stays open unless 10.10-10.12's tail bound is invoked.

## Forecast for the long runs (written 2026-12-22 ~21:55 UTC, before they finish)
--table 1001 (arb): per-step sup over nu = 21..1001 stays at 0.009227 (the ratio falls monotonically to 0.00922600 in float to nu = 301). Time ~5-10 min.
--template 99 1001 1/50 2 1.02 (arb): closes at every nu; X_nu(0)/template falls from 0.47 (nu = 101) like nu^-2 to ~1e-4 at nu = 1001. Time ~10-20 min.

## Scoring of the first forecast (written after the runs to 1001)
- "q = 0.02, N = 99, w = nu^-2 closes": hit. --template 99 1001 1/50 2 1.02: worst X_nu(0)/template 0.4707 at nu = 101, 5.5e-5 at nu = 1001.
- "largest linear channel is k = 2 at a few 1e-3": not measured here; 10.14.3 gives 0.047 (nu = 19) falling to 0.0025 (nu = 99). The middle channels
  (4..nu-3) carry 0.80 to 0.97, and they are NOT linear in the unknown: nested lapses chain up to 2 L0 + 1 = 51 factors.
- "the first inequality to fail is the l-shape": miss. The shape ratio is at most 0.472 (l = 19). Nothing fails in size.
- "H1 stays open above nu = 17": hit, and for a sharper reason (see the note): the plain recursion has no minimal solution, and the majorant's own
  late level grows with L0 (X_b of order 3: 0.277, 0.397, 0.565, 0.819, 1.331 at L0 = 25, 40, 60, 90, 150).
- Time: the long runs took under 2 minutes (forecast 5 to 20).
New forecast for the runs launched now: --template to 5101 ~40 min, closes (ratio falling like nu^-2); --table 2001 ~10 min, per-step sup 0.009227.

## Scoring of the second forecast
- `--template 99 5101 1/50 2 1.02`: forecast ~40 min and closes. Result: launched 21:56, finished before 22:35 (about 38 min); closes, worst 0.47071 at nu = 101, 2.1271e-6 at nu = 5101 (falls like nu^-2). Hit.
- `--table 2001`: forecast ~10 min, per-step sup 0.009227. Result: finished within 14 min, sup 0.0092270 at nu = 21. Hit.
- Not forecast, found: the plain majorant's late level grows with L0 (10.15.3), and 10.14.3's "L0 independence" row holds only for one step from the tables.
