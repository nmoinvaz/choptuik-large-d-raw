# forecast.md (review of #361 second-solution modes)

## F1. Written 2026-12-24 22:20 UTC, before any run of my own

Read so far: A_all_modes_second.md, mode_second.py lines 1-330, the raw folder's README, REPORT, forecast, runs.tsv.

**Where an error is most likely** (ranked by my guess):
1. "float64's floor" for modes 0, 1, 2 (3e-7). The center's own residual is 6e-15 and the eigenvalue condition is 2.7e7,
   so the center's error alone may move mode 0 by about 1e-7. The floor may be the center, not float64.
2. `--tj`: the claim that it is a similarity. The code scales Ls[i,j] by T^(jj - ji): this is D^-1 Ls D with D = diag(T^j),
   exact on the truncated matrix. I expect it to hold; only rounding changes. 0.7 was picked from the condition numbers
   at (40, 21) of the same run: a choice made after seeing the first results, but the answer (count, pair) should not depend on it.
3. Step 4: the imaginary part 1.18738 against the finite-D range. I expect the finite-D range to be a spread of low-order
   extrapolations that grow with the order (1.1741, 1.1759, 1.1771, 1.1777, cubic 1.1834), so the next order gives
   about 1.187 and the all-harmonic value is right; M = 7 of the inner problem is a truncation (M = 5 to 7 moved 0.03).
4. The next eigenvalue (condition 1.5e11): its position is weak but the margin 1.03 is large.
5. `resolvent` and `quotient` were not run for the second solution, so no float64-independent bound for the line exists.

**My program** (mode_s2_check.py): Taylor recursion in the power j of u at complex lambda, unknown h_0; the condition h_(J+1) = 0
is exactly the author's block (J, M) (same truncation), so det S(lambda) is a polynomial of degree 2(J+1)(M+1)/... whose zeros are
the block's eigenvalues. Forecast: zeros of det S at 0, 1, 2 within 1e-6 of exact (center-limited), pair 2.2069765 +- 1.1873819 i
to 1e-7; winding count 5 on Re in [-0.1, 5], |Im| <= omega; 3 on the first solution.
Cost guess: 30 s to 2 min per lambda at (60, 31), 256-bit; a count with about 150 nodes takes 1 to 2 hours on 4 processes.

## F2. Written 2026-12-24 22:47 UTC, after the zeros at (40, 21), before the zeros at (60, 31)

Score of F1: the exact zeros of det S at (40, 21) are 9.446e-6, 1.0000135, 2.0000001 and 2.206976678 + 1.187381915 i
(prec 320): the author's float64 values with `--tj` (9.7e-6, 1.3e-5, 1.1e-7; pair 2.2069767 + 1.1873819 i) are the
same to 3e-7 or better. So at (40, 21) the error is the cut, as the note says (F1 item 2 and the pair: right).
Forecast for (60, 31), exact arithmetic: modes 0, 1, 2 off by 1e-10 to 3e-7 (if the center's own error moves them it is
near 3e-7; if float64 alone, 1e-9 or less); pair 2.2069765 + 1.1873819 i within 2e-8. Each det takes about 40 s,
Newton about 20 dets, so 15 min a zero. Count: 5 on [-0.1, 5] at (60, 31); about 100 nodes, 40 min on 4 processes.

## F3. Written 2026-12-25 00:49 UTC, before the count on 5 <= Re <= 15 and the (80, 31) zeros

Score of F2: modes 0, 1, 2 at (60, 31) are off by 3.4e-17, 7.8e-18, 2e-19 (better than the 1e-10 I forecast: the center does not
limit them), the pair is 2.206976486157 + 1.187381881067 i (forecast 2.2069765 + 1.1873819 i: right), the count on
[-0.1, 5] is 5.00000 from 96 nodes (right), 1924 s with 4 processes (forecast 2400 s: right). Not forecast: at (80, 31) the
determinant needs 512 bits (384 leaves a ball of relative radius 2.8), and the first Newton runs near a zero failed on
the central difference straddling it.
Forecast now: the count on 5 <= Re <= 15 is 0 (author's own bound on the J = 80 block is Re <= 14.41); (80, 31) pair within
1e-12 of the (60, 31) value (the eigenvector's share at j = 60 is 1e-10 of h_0, and the pair changed 3e-20 from M = 31 to 45).
