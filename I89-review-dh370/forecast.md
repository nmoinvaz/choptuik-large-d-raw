# #89 review forecast, written 2026-12-24 23:09 UTC before any rerun

Rerun of D 1000 and D 300 on dh370 (x86-64, OpenBLAS, python-flint 0.9.0) with the author's commands. I expect:
- exit 0 at both D for centre, interval and nk_point.py.
- Every number the certificate prints (Z, r_min, r_max, Y0, Z2, Delta and its radius) equal to the author's digit for digit in the
  logs (arb arithmetic is platform independent), except the float64-matmul parts: Z may move in the 4th digit or later, r_min and
  r_max in the 3rd digit or later (their M3 used Accelerate, mine OpenBLAS; the bounds add gamma terms but the sums differ).
- The nk_point.py log (Z, r, Delta enclosure) equal to theirs in the printed digits, as it did for my #361 rerun (same code, other machine).
- The point script: PASS on the stored records of the author, and also on my own records; the four controls exit 1 on both.
- Time: centre 3-6 min, interval 10-20 min, nk_point.py 10-40 min on one thread each at nice 10; peak memory 1.6, 4.4, 3.0 GB.
- Reading: the join and the stored-Delta test hold. The cone test checks the centre's c only (no bound of the change to the solution).
  I expect the missing pieces in section 4 of the note to be the \"within the basin of Theorem B at D 40 to 60\" and the review of the first program's
  finite-D code, not a numerical failure.

## Score (written 2026-12-25 00:08 UTC, after the reruns)

| forecast | outcome |
|---|---|
| exit 0 for centre, interval, nk_point at both D | right (6 of 6 exit 0) |
| Z, Delta, omega equal digit for digit, float64 parts may move | right for Z, omega, Delta (all digits). Wrong in size: Y0 moved 3e-14 and 4e-13, r_min 3e-14 and 4.5e-13, Z2 and r_max 2.4e-13 and 8.5e-13 relative, far less than the 4th and 3rd digit I allowed |
| nk_point log equal in the printed digits | right (Z, inequality and CLOSES lines identical at both D) |
| point script PASS on both record sets, four controls exit 1 | right. On my records the CSV equals the author's in every cell |
| centre 3-6 min | 5:56 and 6:49 (slightly over at D 300) |
| interval 10-20 min | 14:35 at D 1000 (right); 28:41 at D 300, of which 14 min paused by me for memory (860 s of compute, right) |
| nk_point 10-40 min | 25:16 at D 1000 (right); 44:30 at D 300 (4 min over) |
| peak memory 1.6, 4.4, 3.0 GB | 0.96 GB (centre), 3.77 GB (interval), 1.9 and 2.8 GB (nk_point): all lower |
| cone test is the center's c only | right. My bound closes it, with slack 5.1 at D 300 |
| missing pieces: basin, D 40-60, first-program review, no numerical failure | right. I did not forecast the unreviewed 10^-9 and 10^-24 constants of `distance()`, the missing degree assert in `shift_to`, nor that six of my sixteen faults of the join script pass the verdict |
