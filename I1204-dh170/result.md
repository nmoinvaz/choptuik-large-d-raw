# #1204 result: no collapse at ε 0.2 to 0.031

**No collapse at ε = D − 3 from 0.2 down to 0.031**, rescaling each field's profile by its own height and its half-maximum widths in x and θ (R, outcome rule T = 0.01 of `criteria.md`).
Status: *numerical evidence*. The controls (planted collapse found, planted drift flagged) pass as amended; see the disclosures.

| field | class HX (M 192 to 384) | class LX (M 160 to 320) | r_k of the last three valid pairs, HX | r_k, LX |
|---|---|---|---|---|
| \|p\| | DRIFT | DRIFT | 1.19, 1.26, 1.28 | 1.26, 1.28, 1.33 |
| \|m\| | CONVERGING | CONVERGING | 0.663, 0.647, 0.633 | 0.658, 0.643, 0.666 |
| a − 1 | DRIFT | DRIFT | 0.564, 0.594, 0.594 | 0.585, 0.596, 0.588 |
| e = p² + m² | DRIFT | DRIFT | 2.98, 3.24, 3.39 | 3.15, 3.39, 3.13 |

r_k = sup |R_a − R_b| / |ln(ε_a/ε_b)| over a 41 × 41 window of the rescaled profile R of the pair's D_a, D_b. A collapse needs every r_k below T = 0.01 and falling.
The two chains agree in class and, at the shared pairs, within max(T/2, 30%) (the resolution rule); the verdict printed by `scripts/stage3.py` is NO COLLAPSE.
|p| and a − 1 have no valid pair with D_a ≥ 3.075 (the pulse is open in x there, so the window does not close), so their rows start at the D 3.05 to 3.045 pair.

## Laws (heights in ε 0.045 to 0.033; each ± is a fit spread, not a bound)

| field | h exponent HX | h exponent LX | end spread HX, LX (range over dropping the first or the last D) |
|---|---|---|---|
| \|p\| | −0.3438 | −0.3427 | 0.0020, 0.0015 |
| \|m\| | −0.3332 | −0.3324 | 0.0017, 0.0013 |
| a − 1 | −0.7869 | −0.7851 | 0.0033, 0.0025 |
| e | −0.6009 | −0.6000 | 0.0016, 0.0012 |

The widths are not clean power laws over ε 0.2 to 0.033 (|p|: local w_x exponent 1.17 falling to 0.81, local w_θ exponent 0.07 to 0.21). x_pk and θ_pk move with different local exponents.
The four fields peak at four places (D 3.033: θ_pk 1.15, −0.50, 0.31, 0.96 for |p|, |m|, a − 1, e).

## What each number is

- **The planted floor**: the largest r_k a planted collapse gives on any C3 pair is 9.2e-3 (L, e, 3.0325 to 3.031), on the tilted planted ridge (peak-finder noise, up to 4e-4 of a width in θ). It is an estimator range over the planted pairs.
  Every valid real r_k is at least 0.54 (a − 1), 59 times that floor, so no real pair is at the planted noise.
- **The prediction written before the run** (no COLLAPSE class, every valid r_k ≥ 0.1 at the added pairs, both chains) held: smallest added-pair r_k 1.17 (|p|), 0.63 (|m|), 0.56 (a − 1), 2.98 (e).
- **Resolution**: HX against LX at the same D, sup R (fwhm): |p| 1.1e-5, a − 1 1.1e-5, |m| 1.2e-3, e 9.2e-3 at D 3.0425. These are differences between two M and two chains, not enclosures. e is the largest, below r_k by a factor 300.
- **Marching**: every end-node error of the 22 real states is at most 4.0e-10 (relative), no integrator warnings. D ≥ 3.045 is read on the straight chart, the rest on I1153's tilted chart (R1, R2 pass).

## Disclosures and discrepancies (each is in `criteria.md` under its Amendment)

1. **R3' (tolerance independence of the tilted reader) failed its own fall-rate rule at 5 of 18 covered rows** (`scripts/r3c_run1.out`). d_k is the sup R difference between the default valley march (rtol 1e-12, atol 1e-14) and one at (1e-9, 1e-11), (1e-10, 1e-12), (1e-11, 1e-13) for k = 9, 10, 11. The largest d_9 is 7.9e-8 and the largest d_11 is 7.7e-9; the rule asked for a fall by 3 per decade. The cause of the slow fall was not found.
   The spread over tolerance is at most 8e-8 in sup R (an estimator range over tolerances), against the smallest verdict r_k of 0.54. Amendment 6d records the decision to proceed; t5 may veto it.
2. **The C3 bar was changed after seeing the planted result** (Amendment 6): a post hoc change, written before any real pulse was measured.
3. **The planted drift is detected down to d = 0.03 only** (C4: d = 0.1 and 0.03 flagged DRIFT; d = 0.01 and below read COLLAPSE because the planted r_k is about 0.65 d, below T = 0.01). Real r_k are 0.53 to 3.4.
4. **Thin margin**: the C2 shift control at D 3.045 fires with a thin margin, and the planted floor reaches 9.2e-3 on small-gap pairs against T = 0.01.
5. **A hand-arithmetic slip in C5** (the reported, non-rule control: Amendment 2's hand figure 0.477 where the formula gives 0.496); C7b's node-set check was vacuous at first (Amendments 5 to 5e); R3 as written (plan independence) was empty, since the plan variants carry bit-identical node arrays, and R3' replaced it (Amendment 6).
6. **An order slip** (16:11 UTC): `r3c.py` ran before Amendment 6c was written; I killed it, deleted its unread output and reran after the amendment (Amendment 6c).
7. **Window share**: the valley segment [0.01, 0.02] holds 0.74 to 0.93 of the measurement window at D 3.05 and below. D ≥ 3.045 is read on the straight chart and D ≤ 3.0425 on the tilted chart.
8. **Not done**: the optional secondary D set (3.25 ... 3.0475); no state below D 3.031 has converged.

## Step 3

`step3.md`: a proposal only, no derivation, as there is no collapse. The a-equation at the a − 1 peak reduces to e = ε (a² − 1) (an identity, residual at most 4.9e-8; both mutation controls fire).
G/c = ε (a² − 1) is 0.70 at the |p| peak and 0.80 at the |m| peak, flat in ε, while it is 4.6 at the a − 1 peak and grows as ε^−0.44. The fields' own peaks are in different regimes (*conjecture*).
Widths are O(1) at ε ≥ 0.031, so the asymptotic regime is probably not reached.
