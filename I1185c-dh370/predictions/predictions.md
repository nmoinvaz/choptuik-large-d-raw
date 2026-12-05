Predictions, written 2026-12-05 11:17 UTC before any rebuild of the split (from the run JSONs of I1185b-dh370 by predict.py; the pilot's
calls on a check's own path are of order 1e-16 and move nothing):

- lam_fold (32 items, reads the real run alone): err 1.93e-9 (err_result 1.06e-8), all 32 verdict OK and verdict_result OK; the smallest margin
  200 (N, K 5: C's D* (4 places)), the smallest margin_result 36. 0 BAD, 0 WATCH.
- lam_fold_planted (2 items, reads the planted run alone): err 6.11e-5 (err_result 8.09e-5) at cond 2.2e13, both rows OK; margins 779 (G: the
  chirped plant's r(C)) and inf for "plants not as expected" (quoted 0), margin_result 589. 0 BAD, 0 WATCH.
- --mutate=pool (the two runs pooled again): the 5 C's D* rows of lam_fold BAD (margins 0.0063 to 0.06), the other 29 OK, lam_fold_planted unchanged.
- Every other row unchanged by the split (the table differs only by the lam_fold and lam_fold_planted rows and their order).
