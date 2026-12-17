# I426-mac: lemma 6a(5)'s B at p^ by a multiprecision C^1 CAPD run, against I184's B

Machine: mac (Apple M5, macOS 27.0.1), one process at nice 10. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/426. Code: solver/proof/review_189/ (capd_m5.cpp mode c1mp,
compare.py) on branch wip/i426-capd-mp. CAPD 6.1.0 at commit 37057e5899bccaa6cd5701057b7e6ea5e232ef8b, the build of #189
(~/.cache/capd_check/CAPD, -DCAPD_ENABLE_MULTIPRECISION=ON -DCAPD_INTERVAL_TYPE=NATIVE), MPFR 4.2.2, GMP 6.3.0
(Homebrew), Apple clang 21.0.0; compare.py under Python 3.14.5 (standard library only). The note is
proof/A_lemmas_M.md section 4.4.

Contents.

- inputs/: start6a_I184_phat.txt and path6a.txt, byte copies of I189-mac/inputs/ (sha256 c2e66a3d17e803a4... and
  16111b96a0ce52e6...): the hull of y and sigma(y) at xi1 = 0.3 from I103-macm3/A_M2_6a_M5_sub1e-18.json with w over
  p^ +- 1e-18, as I184 ran, and the real path 0.3 -> 0.067. path_pilot.txt is the pilot leg 0.3 -> 0.29.
- pilot/: capd_m5 on the pilot leg, named by settings (double = mode c1; pNNN = c1mp at NNN bits, oNN = Taylor order,
  t = tolerance). pilot_p128_o12_t1e-30 was stopped at s = 0.30 by hand (no final stop). scripts/pent.py compares the
  radii of two pilot logs; scripts/fc.py is the forecast (the double run's B radii scaled by the pilot's ratios).
- scripts/a_c1mp.sh: the full run and its comparison; MUT=eps runs the coefficient mutation.
- exits.txt: each run's exit status and wall time.

Protocol (written before the full run; the same text is in the note).

- Run: capd_m5 c1mp at 128 bits, order 16, tol 1e-30, from inputs/start6a_I184_phat.txt along inputs/path6a.txt, with
  a 4-hour cap on wall time.
- Comparison: compare.py a --expect=inside against I184-macm3/B_M5_sub1e-18_phat.json, exactly, in rationals: the 38
  real components of X and the four real enclosures of each of the 361 complex entries of B, 1482 in all.
- Acceptance (#426): all 1482 inside, and #189's coefficient mutation (--eps=1e-5), run with the same settings, misses
  I184's X or B in some component (compare.py a --expect=miss, exit 0).
- Forecast: 2.5 h per run (about 1460 steps at 6.2 s). The double run of #189 (I189-mac/a_clean_I184.log) has 928 of
  1482 inside; its 554 misses are radii (midpoints within 9e-4 stored radii of I184's, radius up to 4.47 times).
  Scaling each of its B radii by the pilot's ratio (p128_o16_t1e-30 against double_o20_t1e-17) puts 1388 inside
  (1368 with the median ratio 0.51), so the acceptance is expected to fail.

Pilot (leg 0.3 -> 0.29).

| run | steps | time | B's largest radius | radius / double's, worst block (median) |
|---|---|---|---|---|
| double_o20_t1e-17 (#189's settings) | 3 | 5 s | 1.570e-10 | 1 |
| p128_o20_t1e-17 | 3 | 34 s | 1.578e-10 | 1.00 |
| p128_o24_t1e-30 | 7 | 102 s | 8.50e-11 | 0.61 |
| p160_o24_t1e-40 | 16 | 210 s | 6.43e-11 | 0.49 |
| p128_o16_t1e-30 | 27 | 167 s | 5.97e-11 | 0.47 |

The worst block is rows D+-5, S+-5 against columns D+-1, S+-1, C_0 (80 real entries), where the double run is furthest
outside. Precision alone leaves B's radii as they are (median ratio 0.9998 at #189's settings); smaller steps narrow it.

Results (2026-12-17).

- a_c1mp_clean.log, cmp_a_c1mp_clean.{log,json}: the full run, 1440 steps in 9090 s (forecast 1460 and 2.5 h), exit 0.
  Against I184's X and B: 1482 of 1482 overlap and 1470 of 1482 lie inside, so the acceptance FAILS (compare.py exit
  3). X: 38 of 38 inside (radius 4.44e-10 against 1.07e-09). B: 1432 of 1444 inside, largest radius 8.78e-06 against
  3.03e-05. The 12 not inside are the four real enclosures of B[5][15], B[11][15] and B[0][15] (rows D_5, S_5, D_-5,
  column C_0), each wider than the stored one by at most 4.8% of its radius and past it by at most 7.1e-08 (0.047 stored
  radii), with midpoints within 2.9e-10 of the summed radii. The forecast (1368-1388 inside) missed on the low side: over
  the whole path B's radii fall to 0.30 of the double run's (median; 0.23 in the worst block), against 0.51 and 0.47 on
  the pilot leg. Every entry of this B lies inside the double run's B.
- a_c1mp_mut_eps.log, cmp_a_c1mp_mut_eps.{log,json}: #189's coefficient mutation (--eps=1e-5) with the same settings,
  1440 steps in 8936 s, exit 0. It misses I184's X and B in 421 of 1482 components (X 37 of 38, B 384 of 1444; 887
  inside), up to 3.9e+05 stored radii past X, so compare.py a --expect=miss passes (exit 0): the check can fail.
- pilot/pilot_p128_o16_t1e-34.*: after the runs, the pilot leg at tol 1e-34: 46 steps in 283 s (+70% steps and time over 1e-30),
  B's radii 0.97 of 1e-30's (median; 0.957-0.969 on the 12 entries not inside). Scaled from leg to path as #189's
  settings -> 1e-30 scaled (exponents 1.5-2.1 on those entries), it forecasts all 1482 inside, B[5][15] at 0.98 of
  I184's radius, in about 4.2 h (2450 steps); a rough forecast with a thin margin, not run (over the 3-hour limit).

Protocol of the finer run (written before it; approved by the owner; the same text is in the note).

- Run: capd_m5 c1mp at 128 bits, order 16, tol 1e-34, from the same start box along the same path, with a 6-hour cap
  on wall time: TOL=1e-34 CAP=21600 scripts/a_c1mp.sh, logs t1e-34_clean.
- Acceptance: the same, all 1482 inside, by compare.py a --expect=inside. Only if it passes, #189's coefficient
  mutation runs at the same settings (MUT=eps, also capped at 6 hours) and must miss, by --expect=miss.
- Forecast: about 4.2 hours, all 1482 inside, with B[5][15] (D_5 against C_0) at 0.98 of I184's radius.
- This is the last setting tried; if it fails, the result stands at the better of the two runs.

Results of the finer run (2026-12-17).

- a_c1mp_t1e-34_clean.log, cmp_a_c1mp_t1e-34_clean.{log,json}: 2474 steps (forecast 2450) in 22,654 s of wall time
  (forecast about 4.2 h), started 16:10:55 UTC, ended 22:28:29 UTC; its log reaches STOP xia and the final BOX and JACD
  lines, as the 1e-30 run's does. Against I184's X and B: 1482 of 1482 overlap and 1466 of 1482 lie inside, so the
  acceptance FAILS (compare.py exit 3) and the mutation was not run. X: 38 of 38 inside (radius 4.44e-10, the same as
  at 1e-30). B: 1428 of 1444 inside, largest radius 8.07e-06 against 3.03e-05. The 16 not inside are the four real
  enclosures of B[5][15], B[0][15], B[11][15] and B[6][15] (rows D_5, D_-5, S_5, S_-5, column C_0), each wider than
  the stored one by up to 9.9% of its radius and past it by at most 1.48e-07 (0.099 stored radii), with midpoints
  within 2.8e-10 of the summed radii.
- Against the 1e-30 run, entry by entry: B's radii are 0.937 of its (median; 0.571-1.423, 38% of entries wider), but
  in the worst block (rows D+-5, S+-5 against columns D+-1, S+-1, C_0) they are 1.063 (median; 0.969-1.092), and the
  four entries of column C_0 above are 1.049-1.092. X's radii are unchanged (1.000). So the pilot leg's narrowing of
  3-4% on those entries did not carry over to the whole path; the forecast (all inside, B[5][15] at 0.98 of I184's
  radius) missed, with B[5][15] at 1.099. Why the smaller steps widen column C_0 over the whole path was not studied.
- As registered, this was the last setting tried: the result stands at the 1e-30 run's, 1470 of 1482 inside.
- exits.txt: a_c1mp_t1e-34_clean rc 124 is the deferred alarm (below), not a stopped run.
- load_t1e-34_clean.log: what else ran on this Mac and when, with the run's step at each entry. Unloaded the run took
  6.1-6.5 s per step, as the 1e-30 run did along the whole path, which gives about 4.3 h for 2474 steps. Beside other
  sessions' jobs it took 12-18 s per step (laws/heegner49.py with 8 workers and an hp build, about 17:58-19:40, load
  40-65), 9.4-13.6 s from about 20:40 to 20:54 at load 1.3-2.7 with no other process above 8% cpu (cause not found;
  macOS reported its thermal state nominal; the Mac has 4 performance and 6 efficiency cores), and 12-17 s during
  rustc builds of multidouble and multishoot (about 21:55-22:03, load up to 23).
- Deviation: the 6 h cap was deferred by t5 at 21:40:37 UTC, 30 minutes before it would have fired at 22:10:55, when
  the run was forecast to reach the cap 2-6 minutes short of its end, near s = 0.996. t5 stopped the timeout wrapper
  (SIGSTOP to pid 35877); capd_m5 itself (pid 35878) was not touched, and its computation and settings are unchanged.
  t5's watcher resumed the wrapper when capd_m5 exited at 22:28:29, so the rc 124 in exits.txt comes from the deferred
  alarm, not from a stopped run. The cap is a budget on run time, not a check, so the acceptance is unchanged.
