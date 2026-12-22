# REPORT: B8 closure and (H8)(ii) at M = 3, arc mode (#364), 2026-12-22 21:48 to 22:40 UTC

## Verdict

**Certified (computer-assisted, not reviewed), nothing fails.** Arc mode, K = 4, over the complex box around A(3)'s zero (the zero's
enclosure of A_M.md 6.4, and the hull of its Krawczyk parallelepiped): B8's bootstrap closes for every n >= e^15 (e^14.5 does
not), c(0) = c^K(0); it also closes at d0 = 6.1e7. (H8)(ii) holds for every n >= e^65.4 (delta_ref 200), e^53.1 (400), e^46.5
(1000) at d0 = 0, e^66 at 200 for d0 = 6.1e7. delta_Phi = T + R with T_Phi = 181.395 (inner series, harmonics +-3) and R from
ball arithmetic: the slack of B3_scope 14's assumption is 2.54 (certified 46.81 against sampled 18.46 at ln n 60.714), not 2.26.
No second-implementation difference. Statement, trusted code and assumptions: proof/B3_scope.md 15.

Assumptions named (not proved here): A1 structural zeros are parameter identities (checked exact at three rational points);
A2 eta in (H8)(ii) is lemma S(3)'s (N = 53, k = 20, rho_S 2.63e35) with a factor 1e6 for the change of variables (eta < 4e-31, so
no factor up to 1e20 matters); A3 d0 is a parameter (Lemma LC(3) is missing). Not done: full mode (ln n >= 180), K != 4,
Lemma LC(3), Lemma J(3), B5(2) at M = 3, B5(3)'s box.

## Branch wip/i364-b8cert (patches in ~/out364k/patches/)

```
b6cc839a notes: B3_scope.md 15, B8 closure and (H8)(ii) at M = 3 in arc mode (#364)
16034c70 b8m3: records and tables of the M = 3 arc certificate
e06b7f86 b8m3_cert.py, b8m3_h8.py: B8 closure and (H8)(ii) at M = 3 over A(3)'s box
849f47f1 b8m3_ref.py: second implementation of B8's atoms at M = 3, exact rational
```
The last commit also holds SOFTWARE.md's folder count (`make_doc_index.py write`, the check needed it) and the b8m3_ref.py
`epow` edit for `check_la_sites.py`. New files in solver/proof/: b8m3_ref.py, b8m3_cert.py, b8m3_h8.py, b8m3_csv.py, b8m3_*.json
(7), data/b8m3_{ref,scan,h8,widths}.csv. Raw logs: ~/out364k/ (scan_arc_*.log/.out, h8_*.log/.out, ref_*.log, cert_check_*.log,
widths_*.log, monotone_*.log, forecast.md), for the folder I364-sprite/b8cert/.

## Commands (exit code, decisive line)

| command (cwd solver/proof) | exit | decisive line |
|---|---|---|
| `b8_gain.py bound 15,16,18 --M=3 --outer=arc` (point, before the box) | 0 | closes 15, 16, 18 (1.1), 25 to 50 s |
| `b8m_model.py` | 0 | M = 3: 3.18e-49 OK |
| `b8m3_ref.py check --M=3 --K=4 --csv=data/b8m3_ref.csv` | 0 | EQUAL; 4.07e-60, 4.04e-60, 4.48e-60 |
| same, `--mutate=forcing / det / drop_harmonic / det_sign` (K = 3, 1 point) | 1 each | 0.0909 / 4.7e-8 / 0.581 / 0.787 |
| same, `--mutate=gauge` | 1 | ValueError: C^2 - I not divisible by x^2 - 1 |
| `b8m3_cert.py check` | 0 | (1) zero in box (2) profile 2.5e-76 (3) encloses, within 1 % (0.26 %) |
| `b8m3_cert.py check --mutate=box_shrink / drop_harmonic / det_sign / forcing` | 1 each | |
| `b8m3_cert.py scan 14.5,15,...,70 --box=zero` and `--box=uniq` | 1 | 14.5 no closure; 15 to 70 close; identical digits |
| `b8m3_cert.py scan 15,16,20 --box=uniq --d0=6.1e7` | 0 | closes, P(h)/h <= 0.99 |
| `b8m3_cert.py monotone 15 --box=uniq` | 0 | preconditions j >= 0 hold; P_n(h) < h at 8 larger n |
| same, `--mutate=nmono` | 1 | ln n 13: P(h)/h up to 14.55 |
| `b8m3_cert.py widths 20 --radii=1e-10..3e-1`, `widths 15 --radii=1e-2..1` | 1 | 15: closes to 7e-2, fails at 1e-1; 20: closes to 0.3 |
| `b8m3_cert.py scan 15 --box=1e-1` | 1 | no closure (c lower bound) |
| `b8m3_h8.py` d0 = 0, 37 rows, 25 to 75 | 1 (rows below threshold) | delta_Phi 199.73 at 65.4 |
| `b8m3_h8.py 65.4,65.5,66,67,70 --d0=6.1e7` | 1 | proves 200 from 66 |
| `b8m3_h8.py 70 --mutate=dref_low` | 1 | not proved |
| `b8m3_h8.py selftest` / `--mutate=A1001` | 0 / 1 | Phi 76.5684 vs 76.568 / 3.6e-3 off |
| `wrap_prose.py --since origin/main`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py` | 0 each | |

## Anything wrong in the notes (reported, not fixed)

1. B3_scope.md header (lines 3 to 8): "No M = 3 certificate was run for it, and no certificate code was written" is now false (sec. 15).
2. B3_scope.md 14.2: "b8m_bounds.py's d0 term 4*absf*d0 is 2|F|_1 d0 only at M = 1". With atoms_M's absf = |F|_1/2 it is |2F|_1 d0 at every M.
3. `b8m_scan.py` carries b from a non-closing L to the next L; at M = 3 L = 15 failed ("c lower bound") after 14.5. A cold start
   closes. At M = 1 this could hide a closure; the M = 1 certificates stand (they only claim closures found).
4. `b8m_formal.py --check` at M = 3 uses F with F_{+-3} = 0 (params(M=M)); the exact check of b8m3_ref.py replaces it.
5. B8_constants.md 10: "scripts are written for M = 1 ... kernel cells need a port": only the atoms and (H8)'s part T did; the cells read descriptors.
6. B3_scope.md Contents lacks section 14 (I added 15 only).

## Forecast scored: in forecast.md. Width forecast wrong by 3 orders; thresholds 1.5 to 1.9 high; others right.

## Proposed findings row (status: certified, not reviewed)

F8xx, B8 at M = 3 (#364): *certified* (arc mode, K = 4, over A(3)'s zero box, c(0) = c^K(0), not reviewed): the bootstrap closes for n >= e^15; (H8)(ii) for n >= e^65.4, e^53.1, e^46.5 at delta_ref 200, 400, 1000 (T_Phi = 181.4, R_Phi certified, slack 2.54). Assumes lemma S(3)'s eta and d0 as a parameter; B3_scope.md 15.

## Proposed issue comment

B8 at M = 3, arc mode: certified (not reviewed). Over the complex box around A(3)'s zero (enclosure 5e-13 to 8e-15, hull 1e-10) with K = 4, kappa = 0.3, delta = 0.05, gamma = 0.3: P(h) < h for every n >= e^15 (e^14.5 does not close; closes up to box half-width 7e-2 at ln n = 15, so the box is irrelevant). (H8)(ii): T_Phi = 181.395 plus a ball-arithmetic remainder gives delta_Phi <= delta_ref for n >= e^65.4 (200), e^53.1 (400), e^46.5 (1000); B3_scope 14's slack 2.26 was 2.54. A second implementation (exact rationals, series solved from the original model's residual, different det/adjugate) equals atoms_M to 4.5e-60 at three points; controls all fail as they should. Assumptions: lemma S(3)'s eta bound with a 1e6 factor for the change of variables (eta < 4e-31), d0 a parameter (Lemma LC(3) missing). Still lacking for Theorem B(3): Lemma LC(3), Lemma J(3), B5(2) at M = 3, B5(3)'s box, full mode (ln n >= 180). Branch wip/i364-b8cert, proof/B3_scope.md 15.
