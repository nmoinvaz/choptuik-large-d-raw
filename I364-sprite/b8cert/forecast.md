# Forecast, written before the first M = 3 box run (2026-12-22 22:00 UTC)

Written after reading B3_scope 12 and 14 and the scripts, and after one point-level run (centre of A(3), no box, arc,
d0 = 0, `b8_gain.py bound 15,16,18 --M=3 --outer=arc`: closes at 15, 16, 18; 25 to 50 s per ln n). No box run yet.

| quantity | forecast | range |
|---|---|---|
| second implementation of the atoms equals atoms_M at 3 rational points | equal to 1e-60 | a difference is a finding that stops the task |
| closing ln n, arc, d0 = 0, A(3)'s uniqueness box (hull 1e-10) | 15 (14.5 does not close) | 14.5 to 16 |
| loss against the point value 15 from the box | none (box width 1e-10, atom balls about 1e-9 relative) | 0 to 0.5 |
| box half-width at which the closure at ln n = 20 is lost | 1e-4 | 1e-5 to 1e-3 (M = 1 closes at 2e-6) |
| (H8)(ii) threshold, d0 = 0, delta_ref 200 / 400 / 1000 | 67 / 55 / 48 | 62..72 / 50..60 / 43..53 |
| certified R_Phi against B3_scope 14's 2.26 x sampled | 2.5 to 3.5 x sampled (slack larger than M = 1's) | 2 to 5 |
| (H8)(ii) at M = 3 needs lemma S(3)'s eta bound | not in the repository as a number: named assumption | |
| run times | atoms 1 to 5 s; one closure scan 0.5 to 2 min per ln n; one (H8) row 1 to 5 min; second implementation 1 to 10 min | |
| first inequality that fails, if any | (H8)(ii) at delta_ref 200: delta_Phi = T + R exceeds 200 below ln n about 65 | |
| monotonicity | the M = 1 argument (Lemma D + e <= 0 terms + kernel cells monotone in n0) carries over; its preconditions (j >= 0 of Neta, det - 1, Gamma) hold at M = 3 | |
2026-12-22 21:52

## Scored (22:35 UTC)

| quantity | forecast | measured | |
|---|---|---|---|
| second implementation equals atoms_M | 1e-60 | 4.5e-60, three points, K = 4 | right |
| closing ln n, box | 15 | 15 (14.5 fails), boxes zero and uniq | right |
| loss from the box | none | none | right |
| box half-width where ln n = 20 closure is lost | 1e-4 (1e-5 to 1e-3) | not lost to 0.3; ln n = 15: lost at 1e-1 | wrong, 3 orders |
| (H8)(ii) threshold at 200 / 400 / 1000 | 67 / 55 / 48 | 65.4 / 53.1 / 46.5 | inside the ranges, 1.5 to 1.9 high |
| certified / sampled R_Phi | 2.5 to 3.5 | 2.54 | right |
| eta named assumption | yes | yes (lemma S(3) numbers, A2) | right |
| times | atoms 1 to 5 s, scan 0.5 to 2 min per ln n, (H8) row 1 to 5 min, ref 1 to 10 min | 1 s, 10 to 35 s (failing L 115 s), 12 s, 50 s | faster |
| first failing inequality | (H8)(ii) at 200 below ln n ~ 65 | yes: the only one, delta_Phi = 200.1 at 65.3 | right |
