
## capd_path_taylor.py pilot, leg 1 (ray 4000000/11881 -> 15625/49), order 56, tol 1e-75
Forecast (11:38 UTC 23 Dec): 2 to 4 steps (radius of convergence ~ |r| ~ 300, step ~ 0.045 R), under 2 min; y inside BOX at ray0.056 (all 51).
Scored: 2 steps, 4.5 s, all 51 inside the ray0.056 BOX (closest 0.08 radii from an edge). Forecast met.

## capd_path_taylor.py full run: centre + 16 central-difference starts (h = 1e-12) + 2 mutations (leg 1)
Forecast (11:38 UTC 23 Dec, from date -u): each full run 60 to 150 steps, 2 to 6 min; 6 at a time, about 15 min in all.
Centre: all 10 stops x 51 components inside BOX. Central differences: inside or beside JAC (JAC radii at arc8 up to
1.6e-6; the start's error is the column radius 1e-25 times h, so differences of 1e-13 relative are not expected).
Both mutations: compare exits 3 at ray0.056.
Scored (11:52 UTC): centre 310 s, 37 arc steps, all 10 stops x 51 inside BOX (forecast of 2 to 6 min and inside: met).
mut_eq and mut_start: compare exit 3 (met). Central differences at h = 1e-12: col0 has 1 of 510 components outside by 0.216
radii at ray0.056 (forecast said inside or beside). Cause by test: truncation of the central difference, scaling as h^2
(h = 1e-10: 50 of 51 outside by 1.2e4 radii; h = 1e-14: 0 outside). The h = 1e-12 batch was stopped and redone at 1e-14.

## capd_path_taylor.py, 16 central-difference starts at h = 1e-14
Forecast (11:55 UTC 23 Dec): 3 waves of 6 jobs, each 5 to 8 min, about 20 min in all. Every one of 8 columns x 10 stops x
51 components inside its JAC interval (the start error is the column's radius times h, far below the JAC radii).
Scored (12:19 UTC): 16 jobs in 24 min (forecast 20: close). Columns 0 and 1 pass at h = 1e-14 (0 of 510 outside). Columns 2 and 3
have 2 of 51 outside at arc8 by 0.63 radii, columns 4 and 5 50 of 51 by up to 2.26e3 radii, column 6 by 5.8e5 radii.
Forecast missed: the error I named (the start's) is not the one; the central difference's truncation error h^2 f''' / 6
grows with the column's index, because f''' is larger the narrower X'_k is (1e-34 to 1e-36) while h was the same for all.

## capd_path_taylor.py, 16 central-difference starts at h = 1e-22
Forecast (12:19 UTC, from date -u): the truncation error falls by (1e-22 / 1e-14)^2 = 1e-16, so column 6's 5.8e5 radii become
about 6e-11 radii. The integrator's own error, tol 1e-75 over 2h = 2e-22, is 5e-54, far below the smallest nonzero JAC
radius at arc8 (5.9e-39, column 1). Every one of 8 columns x 10 stops x 51 components inside or beside JAC. 3 waves, 24 min.
Scored (12:41 UTC 23 Dec): 16 jobs in about 22 min (forecast 24: met). All 8 columns x 10 stops x 51 components inside or beside
JAC (0 outside in every column; forecast met). Control: column 2's plus start with column 3's minus start: 500 components
outside (exit 3).
