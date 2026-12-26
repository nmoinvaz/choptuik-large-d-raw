# Task's own forecast (from the task text, before any run)
"From the flat case, the size of the shift is of order one, so l = 2 is the case to watch." Score: wrong. At D = infinity the shift is exactly 0 (the
equations depend on lambda and l only through lambda + l); at D >= 200 it is below 5e-4 to the right (first solution).

# Forecast (written 2026-12-26 08:05 UTC, before the table runs)

Run: `mode_tensor.py modes L D` for L in 2,3,4,6,10,20 and D in inf,10000,2002,1114,500,200 (first solution), L in 2,3 at D = inf (second solution),
both classes of the half period, at (J, M) = (46, 17) with (38, 17) and (46, 13) for the changes. 4 processes under nice. About 80 s per case.

Time: 72 + 4 cases of 80 s on 4 processes: 25 min.

Result, from the flat case and the D = inf runs so far (the spectrum there is -l - k to 1e-7):
- every rightmost lambda lies within 0.05 of -l, so the largest Re lambda in the table is below -1.9 (l = 2 at D = 200 is the closest to 0 in relative terms);
- the shift from -l is O(1/n) at most, so it grows toward D = 200 and with l (l^2/n);
- the odd and even classes give the same Re lambda (they are one family shifted by i omega), the half-period sign + and - differ by O(1/n);
- no lambda right of 0 (a finding would be a surprise, and would be tested twice first).

## Score (08:15 UTC, first table run, 38 cases, 603 s)

- Time: forecast 25 min for "76" cases (the count was wrong: the table has 38); the run took 10 min. 
- First solution: every rightmost lambda is within 4.4e-5 of -l for the + family, and the - family lies between -0.40 and +0.0005 of -l. Forecast "within 0.05 of -l": right for l <= 4, wrong for the - family at l >= 6 and D <= 500 (to -0.40, to the left).
- "Largest Re lambda below -1.9": right for the first solution (-1.99955); wrong for the second solution, whose l = 2 rightmost is -1.793 (the l = 0 test field has a growing pair, +0.207 +- 1.187 i).
- Odd and even classes equal: right. No lambda right of 0: right.
