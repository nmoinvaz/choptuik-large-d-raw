# forecast (t5 task #366n), written before the runs

## Part 3, written 2026-12-23 before any run of part 3

Chain C (u* = 0.012996, r_p 0.139, L0 = 65). Closing ln n of each hypothesis, from the stored records and scaling:

| hypothesis | forecast of its closing ln n |
|---|---|
| lemma S, path in D, B5(1) constants | n-free (no ln n) |
| B5(1) at the fixed edge (start, Z = 0.0089): the eps-part | below 45 (the margin 1 - lambda = 0.003 is eaten when ell ~ 3e-3, ell ~ e^{-0.6 ln n}) |
| LC arc | 45 (the record's own L0) |
| (H8)(ii): B8's data at zb 0.0092 / 0.0089 | 64 and 63.5 to 64: B8 stops closing there |
| J1 H2 pad 1e-9 | 61.8 (need 4.0e-11 at 65, proportional to 1/n) |
| J1 r_tot < 1 (G5 split) | 60.0 (jscan record) |
| F' ball (XBALL 2e7) | n-free in the coefficients; closes at 65; unknown below |
| B7 (the implicit function step) | 64.80 (record) |

Largest: B7 at 64.80, B8 next (about 64). So e^65 is a record's L0, not a limit: the same chain at L0 = 64.8 should close,
n0 = e^{64.8}. Moving u* to 0.0135 should lower B7 by 0.5 to 1.0 (slope 2.3 per 0.001 falling by 0.8 per step: -1.5 then
-0.7), to 64.0 +- 0.3, where B8's own limit (about 64) binds. Past 0.0135 nothing gains; F' (R_Phi, XBALL) or lemma S's
edge (0.013662) fail first, most likely F''s ball at u* = 0.0134 to 0.0136. Best forecast chain: u* = 0.0134, L0 = 64.2,
ln n0 = 64.2 (+- 0.4). Time: B8 scan + (H8) 1 to 3 min per L0 and zb; a chain 40 to 60 min at nice 10; 4 in parallel.

## Part 3, runs (written 2026-12-23 16:12, after the B8 probes and the consts screens, before the three chains)

Screens so far: B8 at zb 0.0089 closes at L0 = 64, 63, 61, 58 (delta_Phi 575, 686 at 64, 63) and at zb 0.0092 at 64, 63: B8 does
not limit anything above 58. `consts` at r_p 0.139: R_Phi 204.9 (path) and 253.4 (real) at u* = 0.0135, against 169 and 193 at C.
Chains (all r_p 0.139, r1 0.00888, delta_ref 1,1000,10,20, pad 1e-9, one core each, nice 10):
 E1: xi 0.1162, u* = 0.01350244, L0 = 64.2  -> forecast: all hypotheses close; B7 ln n0 = 64.0 (+-0.4); n0 = e^{64.2}. About 45 min.
 E2: xi 0.1148, u* = 0.01317904, L0 = 64.6  -> B7 ln n0 = 64.4 (+-0.3); n0 = e^{64.6}.
 E3: xi 0.114,  u* = 0.012996 (chain C), L0 = 64.8 -> B7 64.80 again; closes at 64.8 or fails at B7 by 0.0 to 0.1.
Hypothesis most likely to stop E1 first: F''s ball at XBALL = 2e7 (R_Phi 253 against 193) or H2's pad; if not, B7.

## Part 3, round 1 scored (2026-12-23 16:53) and round 2 forecast (written before round 2)

Round 1 against the forecast: E1 B7 ln n0 = 63.80 (forecast 64.0 +- 0.4: inside), E2 64.40 (64.4: exact), E3 64.80 (64.80: exact).
Every hypothesis closed in all three; the F' ball did not stop E1 (crude max x 7.2e5 against XBALL/20 = 1e6, nearer than I
forecast), H2's pad did not (need 3.6e-10 against 1e-9), J1's split closes from 61.5. B8 closes at zb 0.0089 down to 50 at
least (I had forecast about 64), B5(1) at Z = 0.0089 closes from 56.5, at the start edge from below 30. Time: 39 min a chain,
three parallel, against 40 to 60.
Round 2 (trimmed chain, no controls, which round 1 ran; r_p 0.139, r1 0.00888, delta 1,1000,10,20, pad 1e-9):
 E4: xi 0.1166, u* = 0.01359556, L0 = 63.7  -> B7 ln n0 = 63.65 (slope -1.6 per 0.001 from E1's 63.80); closes at 63.7
 E5: xi 0.1162, u* = 0.01350244, L0 = 63.9  -> B7 = 63.80 again; closes at 63.9
 E6: xi 0.1164, u* = 0.01354896, L0 = 63.7  -> B7 = 63.72; closes at 63.8 or fails at B7 by 0.02
Lemma S's edge r_p^2/sqrt 2 = 0.013662 is the wall: B7 at the edge ~63.6, so e^{63.7} is the best this chain gives. r_p = 0.140
(edge 0.01386) does not help: R_Phi doubles (440 at u* 0.0138 against 211 at 0.0136), which costs more in ln C_E than the
larger u* gains. A chain takes about 30 min without the controls.

## Round 2 scored (2026-12-23 17:20)

E4 B7 ln n0 = 63.65 (forecast 63.65: exact), E5 63.80 (63.80: exact), E6 63.75 (63.72: off by 0.03, and above its L0 = 63.7, so E6
stands at e^{63.75}). All hypotheses closed in E4 and E5 at their L0. Time 27 min a chain against the forecast of about 30.
The wall: B7 falls 1.6 per 0.001 near 0.0136 as forecast; lemma S's edge 0.013662 is 0.995 away from E4, so about 63.55 is the best the
chain family gives. r_p = 0.140 doubles R_Phi (440 at u* = 0.0138): as forecast, not run.
Total runs of part 3: 16:03 to 17:20 = 77 min of wall time (probes, round 1 39 min, round 2 26 min; three chains in parallel).
