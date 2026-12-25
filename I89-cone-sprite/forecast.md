# Forecast (written 2026-12-25 13:38 UTC, before cone_range.py exists; from the samples' norms n[1] and A_finite_D.md section 2)
m = |c| at the top end of each box (c grows with e, 1.5347 at e=0 to 1.5231 at D=300 and 1.517 near D=200 from sample n[1]).
It FALLS with e, so the largest e m^2 is at the top end of each box.
| box | e range | e m^2 at top end (forecast) | rho/(e m^2) |
| 1 | [0, 1/2000]        | 1.18e-3 | 34 |
| 2 | [1/2000, 13/10000] | 3.06e-3 | 13 |
| 3 | [13/10000, 21/6250] | 7.8e-3 (3.36e-3*1.523^2) | 5.1 |
| 4 | [21/6250, 1/198]    | 1.16e-2 | 3.4 |
At e = 0 the bound is 0 (e m^2 -> 0 linearly). |Y(0,1)| about 2.7 everywhere; the smallest is expected at one end of a box,
and it must stay far from 0 (2.7 minus ball radius ~1e-12).
My own |c| should agree with n[1] to 3-4 digits and be smaller than it by the 1e-9 or so that the sample adds.
Risks: tail of the truncated fields (crude majorant exp(rho |E|/2) is 2.9 against 1.52, so only the tail may use it);
run time of the fields in ball arithmetic: unknown, first try on one center with a pilot.

# Score (14:40 UTC, after the runs of run_final.log, nodes.log, single.log, fit.log, planted*.log)
| box | forecast e m^2 at top end | got (bound on the last interval) | forecast ratio | got |
| 1 | 1.18e-3 | 1.1789e-3 | 34 | 33.96 |
| 2 | 3.06e-3 | 3.0537e-3 | 13 | 13.11 |
| 3 | 7.8e-3 | 7.8296e-3 | 5.1 | 5.114 |
| 4 | 1.16e-2 | 1.16603e-2 | 3.4 | 3.434 |
The e m^2 forecasts were right to 0.5% (the bound sits above the point value at the node by the interval width: eps up to 0.11 in E, 0.4% in m).
|Y(0,1)|: forecast about 2.7, got 2.7192 (box 1, e = 0) to 2.7313 (D = 200); smallest 2.7192, so right.
|c| against the samples' n[1]: forecast "smaller by about 1e-9"; got smaller by 5e-5 to 1.2e-3 (their n is raised for the neighborhood of the node): wrong in size, right in sign.
Run time: forecast "unknown, pilot first". Got 3.5 s per interval at N=70 and 8-10 s at N=100, L=64; a box of 32 intervals plus the bisection for the reach: 6 minutes on 4 processes in all four boxes.
A surprise: at N = 70 the tail of Phi (4.5e-6) made eps 9e-6 and my |c| at D = 1000 was 2.8e-7 above the printed 1.532498; N = 100, L = 64 gives 1.5324984596, within the rounding of the printed digits. Fixed by the window, not by loosening a test.
A bug found by reading, before any run was used: ZN held the norm of Z without its remainder (the cross terms subtracted it), fixed before the final runs.
