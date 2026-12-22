# Forecasts (written before the runs)

## lemma 6a(7) rerun (step 5 of the task), written 2026-12-21 22:18 UTC
Command: win2's `main` job of step4.sh, on my re-export (identical to win2's export, cmp).
| item | forecast | range | basis |
|---|---|---|---|
| wall time | 1500 s | 900 to 3000 s | win2 1427 s (Core Ultra 7 265K); this sprite is slower per core, one thread |
| steps | 618 | 618 | same code and arithmetic |
| rho_6a | 0.14805 (arb ball) | 0.1480 to 0.1481 | win2; Linux/Windows differ only in numpy eig / QR pivoting |
| max radius of B | 7.84e-10 | 7.5e-10 to 8.2e-10 | win2 |
| stored ball | midpoints of B bit for bit, radii may differ in later digits | | #111's rule |

## full disc recheck (extra), written 2026-12-21 22:24 UTC
`lemma6b1_cover_M.py recheck` over all 22 rows (592 discs), 2 processes, from win2's stored inputs (no Lohner step).
| item | forecast | range | basis |
|---|---|---|---|
| wall time | 15 min | 8 to 30 min | 2.6 s per disc at rows 21, one process: 592 x 2.6 / 2 = 13 min |
| discs certified | 592 of 592 | | win2's stored verdicts |
| Lam vs stored | within 3e-8 relative on every disc; some above LAM_TOL 1e-9 (reported as FAIL lines) | 1e-12 to 1e-6 | disc 13 of row 21: 2.6e-9 |

## C1 planted truth at M = 7 at h = 1e-9 (extra), written 2026-12-21 22:33 UTC
`lemma6b1_cover_M.py ray --c1 --h=1e-9 --tag=_rev` (own runs dir), stopped after row 11 (|u| 234.96) is saved, then
`c1check --h=1e-9` (rows 1, 6, 9, 11), `--mutate=nov`, `--mutate=far`. Win2's c1check at h = 2e-14 could not run `nov`
(inflation 1e-11 swamps a move of 2.8e-15); at h = 1e-9 a move of h shifts y+ by about 1.4e-10, above tol = 1e-11.
| item | forecast | range | basis |
|---|---|---|---|
| ray to row 11 | 45 min, 12 rows, set radius at row 11 about 5e-9 | 25 to 120 min; radius 1e-9 to 1e-7 | win2: radius 1.0e-11 inflated, 3e-13 raw at h 2e-14, scaled by 5e4 |
| c1check | exit 0, every point inside | exit 0; fails if M = 7's derivative columns are wrong | M = 5 passes at h = 1e-9 |
| c1check --mutate=nov | exit 0 (fires: off-centre points outside the centre set) | | 1.4e-10 > tol 1e-11 |
| c1check --mutate=far | exit 0 (fires) | | move 1e-8 |

## c1check with a strict inflation (extra), written 2026-12-21 22:36 UTC
`c1check --c1tol=1.5e-15` (the option exists: lemma6b1_cover_M.py:1040), clean and `--mutate=nov`, on win2's ray.json.
Win2's log: largest excess of a point over its uninflated-by-tol set 9.2e-16 (clean), smallest excess of an off-centre
point over the centre set 2.8e-15 (nov), both against inflation 1e-11.
| run | forecast | basis |
|---|---|---|
| clean, tol 1.5e-15 | exit 0 | 9.2e-16 < 1.5e-15 |
| nov, tol 1.5e-15 | exit 0 (fires: every off-centre point outside) | 2.8e-15 > 1.5e-15 |

## independent disc check (review_360/check_6b1_m7.py), written 2026-12-21 22:47 UTC
Rows 15 to 21 (the new design's rows), discs 0, middle, last (21 discs), two processes; controls `--mutate=sign` on row 21 disc 13
and `--r_scale=2` on row 21 disc 13.
| item | forecast | basis |
|---|---|---|
| time | 40 s per disc at r 8 to 16, n 50 to 60: 15 min per process | one disc, r 8, n 50: 26 s |
| verdict | every disc certifies, Lam within 0.1 of the stored | the stored Lam 0.213 vs 0.2126 for row 21 disc 0 |
| sign control | exit 3 | the wrong sign breaks the low coefficients |
| r_scale 2 | exit 3 (a disc of radius 16 at |u| 45.5 reaches the singularity near u = 38) | F778 |
