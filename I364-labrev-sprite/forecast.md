# Forecasts (written before the runs; scored below as they finish)
Run 1: flow M=3 u*=0.0045 z1=5.0429e-4 (1761 panels, ~0.5 s each): forecast 15 min; ||(I+R)^-1|| <= 1.0560 (+ <1e-6), Sigma ~1.264,
  radius of I+R < 1e-6; raw label balls overlap the author's in every entry. Risk: radius growth through the product (wrapping): then add a frame.
Runs 2,3: flow M=3 u*=0.00855 and 0.0072 (same z1), ~16 min each: forecast ||(I+R)^-1|| <= 1.1122 / 1.0913 (+<1e-5), Sigma 1.5754 / 1.4660 (my pieces are 0.25 wide too), raw balls overlap.
Run 4: M=1 control (1.5 min): forecast overlap with the record in every entry (record radius 4.5e-3).
Run 5: flow M=3 u*=0.00855 from z1=1e-4 (h<=10, ratio 0.05; ~1000 panels at ~1 s): forecast 20 min; ||R|| ~0.59-0.60, ||(I+R)^-1|| ~1.11-1.15;
  p4: observed ||(I+R_a)^-1(I+R_b) - I|| (a: 5.04e-4, b: 1e-4) below the Groenwall bound (exp G_a - exp G_b)/(2 - exp G_b) = ~0.08, expected observed ~0.03-0.06.
Scores so far: run 1 (0.0045): forecast 15 min, took 850 s (14 min), result ||(I+R)^-1|| 1.056034 = author's to 1e-15, radius 5e-23 (forecast <1e-6: right, much below), raw balls overlap: right.
 runs 2,3: 885 s and 897 s (forecast 16 min: right), 1.091286 / 1.112179 (right), Sigma 1.465977 / 1.575389 (forecast "same as author": right to 5e-5).
 run 4 (M=1 control): 193 s with 4 procs (forecast 1.5 min: too fast a guess, load), overlap: right.
 run 5 (z1=1e-4): 882 s (forecast 20 min: right), ||(I+R)^-1|| 1.1135 (forecast 1.11-1.15: right), observed change 0.0251 (forecast 0.03-0.06: lower), bound 0.0824: right.
 box runs: forecast radius(IR) ~ author's (2.5e-4 at 1e-9, 2.5e-2 at 1e-7); not scored yet.
Final-code reruns (points 0.00855 with finer pieces at the end, z1=1e-4): forecast 15-18 min each.
Final scores (date -u 2026-12-23 13:3x): box runs: forecast radius of I+R like theirs (2.5e-4 at 1e-9, 2.5e-2 at 1e-7); result 7.9e-7 and 7.9e-5, 300 times smaller (forecast wrong,
 the frame of the midpoints of V, Lambda removes their wrap); ||(I+R)^-1|| 1.112180 / 1.112328 against their 1.1128 / 1.18 (forecast "agree": right for 1e-9, tighter at 1e-7).
 Sigma: forecast "coarse pieces give 1.5754 like theirs": mine 1.5765 (right in kind); on fine pieces 1.5701 (not forecast). Final point runs 15-17 min each with 4 procs (forecast 15-18: right).
 Sensitivity forecast (not written before): the true change of the raw matrix per unit of x about 2: found 1.7e-7 per 1e-7.
