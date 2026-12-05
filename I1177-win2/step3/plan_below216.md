# I1177-win2/step3: the next held-out check below D 216, the plan, written before any run (2026-12-05, after P3)

Desk only. Nothing runs until t5 says. Inputs: mm5's P1, P2, P3 (`I1177-mm5/below250`, raw 748fc0b8b), predict.py of main on the 22 records (D 250 to 20000, 40 seeds) at 141 D from 146 to 216 in steps of 0.5
(`plan_below216/grid146.{log,csv,json}`: coverage check passes at all 141, controls fire, exit 0, `--shift_record=250`), `plan_below216/plan_chain.py` (the guess model and the chain).

## 1. Is D 180 the better first step? No: it cannot be the first solve under the recipe; D 206 is.

The guess of `ladder_new.sh` is the degree-2 interpolant in 1/(D−2) through the three nearest M 32 states, Delta included (`form_s_lastnode.py guess --deg 2`, np.polyfit through the sources).
`plan_chain.py` reproduces the guess distance mm5 recorded: P3 −2.9768e-8 (recorded 2.9768e-8), P2 −1.8249e-8 (1.8250e-8). Its distance from the fit's value C (C is within 0.06 E of the solve, 1e-19 to 1e-17 here, so it is the truth to 10 digits)
at D below P3, from the sources P3, P2, P1:

| D | 210 | 206 | 200 | 196 | 190 | 180 | 170 | 160 | 150 |
|---|---|---|---|---|---|---|---|---|---|
| guess − C | 1.2e-8 | **2.9e-8** | 7.5e-8 | 1.2e-7 | 2.3e-7 | 5.6e-7 | 1.2e-6 | 2.3e-6 | 4.2e-6 |

mm5's largest converged guess is 3.0e-8 (P3 2.977e-8; D 259.8994 3.0e-8, start |F| 1.4e-8, 3 jump iterations). D 180 from P1 to P3 would start 19 times beyond it, D 150 140 times. The first step is D 206.

## 2. The chain (the recipe unchanged: degree 2, each step's guess no farther than 3.0e-8)

Each step takes the three lowest-D solved M 32 states (`release_ls_h13_D*.npz`) as sources; step 1's are mm5's rls13 states (blobs: P1 364bdd678a8d6ef8d4f0a1c41356de346e9236aa, P2 c49818aec90102a5cf2afc6dcc9cff425effae35,
P3 3dd11cbbfe2576fff71e31f9774efb0bd2a34177), later ones this chain's own (blobs cited before the next step starts). The truth of a source is its converged Delta; here C stands in for it (the difference, up to 2e-17, is below the distances).
E is predict.py's at that D; the share of E is the trend of the three solves, 0.0066, 0.036, 0.058 at 4.4, 21.9, 33.9 below D 250 (log-log slope 1.04 then 1.13): share = 0.0581 ((250 − D)/33.87)^s, s = 1.04 to 1.13. It is a three-point trend and a prediction, not a bar.

| step | D | sources | guess − C | E | share of E | \|direct − C\| | c23 model | cap / c23 | kmax | job, 3 threads (min) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 206 | 245.637, 228.131, 216.131 | −2.93e-8 | 1.02e-17 | 0.076 to 0.078 | 7.8e-19 to 8.0e-19 | 7.1e-26 | 1.40 | 23 | 113 to 126 |
| 2 | 196 | 228.131, 216.131, 206 | −2.93e-8 | 2.54e-17 | 0.094 to 0.098 | 2.4e-18 to 2.5e-18 | 9.0e-26 | 1.12 | 23 | 119 to 133 |
| 3 | 187.5 | 216.131, 206, 196 | −2.69e-8 | 5.59e-17 | 0.110 to 0.116 | 6.1e-18 to 6.5e-18 | 1.1e-25 | 0.91 | 25 | 135 to 152 |
| 4 | 179.5 | 206, 196, 187.5 | −2.73e-8 | 1.19e-16 | 0.125 to 0.133 | 1.5e-17 to 1.6e-17 | 1.3e-25 | 0.75 | 25 | 140 to 157 |
| 5 | 172 | 196, 187.5, 179.5 | −2.82e-8 | 2.45e-16 | 0.138 to 0.149 | 3.4e-17 to 3.7e-17 | 1.6e-25 | 0.61 | 25 | 144 to 161 |
| 6 | 165 | 187.5, 179.5, 172 | −2.96e-8 | 4.88e-16 | 0.151 to 0.164 | 7.4e-17 to 8.0e-17 | 2.0e-25 | 0.51 | 25 | 148 to 166 |
| 7 | 159 | 179.5, 172, 165 | −2.61e-8 | 8.92e-16 | 0.162 to 0.178 | 1.4e-16 to 1.6e-16 | 2.3e-25 | 0.43 | 25 | 152 to 170 |
| 8 | 153 | 172, 165, 159 | −2.81e-8 | 1.65e-15 | 0.174 to 0.191 | 2.9e-16 to 3.2e-16 | 2.8e-25 | 0.36 | 25 | 155 to 174 |
| 9 | 147.5 | 165, 159, 153 | −2.84e-8 | 2.95e-15 | 0.184 to 0.203 | 5.4e-16 to 6.0e-16 | 3.3e-25 | 0.30 | 25 | 158 to 177 |

D 180 is the fourth solve (D 179.5, 9.0 h at 3 threads in all), D about 150 the eighth (D 153) or the ninth (D 147.5): 25 h. The steps are sequential: the next guess needs the previous h13 state, and two jobs at once break the memory rule below.
The chosen D are on the 0.5 grid; each is re-derived from the previous steps' real Deltas before its run (as mm5 did), and a step that comes out beyond 3.0e-8 is shortened.

## 3. h25: the c23 cap is crossed at D 191, not 174

mm5's two-point line puts the cap (pending |c23| at h23 above 1e-25 triggers h25) at D 174. All seven stored and pilot values, D 263 to 216, follow one power law, |c23| = 2.329e-26 (263/D)^4.584, within 0.5%
(D 263: 2.32e-26, 253.07: 2.79e-26, 245.64: 3.20e-26, 228.13: 4.49e-26, 216.13: 5.70e-26; model 2.33, 2.78, 3.19, 4.47, 5.73). It reaches 1e-25 at D 191.4 (the two-point line is the same curve read too low).
So step 3 (D 187.5) and every step below it needs h25 under the cap, and the D 180 and D 150 checks both do. c25 should stay far below the cap: c23/c21 is 0.0021 at D 216, so c25 is of order 0.002 c23, 6e-28 at D 150 (an estimate, not a measurement); on that reading h25 is sufficient well below D 150. Two ways, t5 to choose:
(i) the recipe unchanged: KMAX 25 from step 3 (ladder_new.sh's eighth argument), about 9.5 min more at 4 threads per step (the third column's kmax and the times above include it);
(ii) the cap raised to 1e-22 for these solves, written before the run: the pending at h23 is 3e-25 at D 150 against an err_sum of 5e-20 (6e-6 of it), so h25 would move nothing the check can see. I would take (i): the cost is 8%, and the recipe stays the one P1 to P3 ran.

## 4. An option that shortens the chain: a degree-3 guess (needs your word and one cheap test first)

`form_s_lastnode.py guess` fits np.polyfit of the given degree through all given source states, and `ladder_new.sh` passes `--deg 2` (line 39) with three sources; four sources and `--deg 3` is a one-token change of a pinned tool (a recipe change: blob changes,
disclosed). On the Delta component it would have given, against the degree-2 guess mm5 ran: P3 +2.1e-10 (degree 2: −3.0e-8), P2 +8.7e-11 (−1.8e-8), 150 and 200 times nearer. From P3, P2, P1 and D 250 it reaches (guess − C):
D 200 7.7e-10, 190 3.0e-9, **180 9.0e-9**, 175 1.5e-8, 170 2.3e-8, 167 3.0e-8, 160 5.3e-8, 150 1.2e-7. A chain of three: D 180 (9.0e-9, share 0.124 to 0.132), D 154.5 (3.0e-8 from 245.6, 228.1, 216.1, 180; share 0.171 to 0.187), D 147 (7.5e-9), against four and eight steps.
The Delta distance is a proxy: what the jump needs is the guess's |F| per block (mm5's P3 guess: 4.5e-10 to 2.5e-8, horizon over largest other 8.3). Step 0, before any solve and about two minutes of guess and jump, no tail: build the degree-3 guess at P3 (sources P2, P1, 250, 253.068)
and at P2, run the jump, and compare the guess's |F| per block and the jump with mm5's logs. If the degree-3 guess's |F| is not smaller than the degree-2 one's, or the jump does not converge, the option is dropped and the chain of section 2 stands.

## 5. Bars and stop rules (fixed now)

Per step, written again with the step's real sources before its run:
1. B1: |direct − C| ≤ E (E from the table, 17 digits in `grid146.csv`); also reported: against E + err_sum, in units of E, and the share against its predicted band. A share above twice the band is reported before the next step; a share above 0.5 stops the chain; above 1 the fit does not extrapolate to that D and the rows below the last passing D wait for solves.
2. B2: final octo-double |F| ≤ 1e-48, k* stage rc 0, ks gate's last change ≤ 1e-64, err_xcheck_M / err_sum ≥ 0.5. B3: err_sum ≤ 1e-19 (P2 5.6e-20, P3 5.3e-20).
3. G: the recorded guess off the converged jump by more than 10 times its predicted distance (the table's fourth column, 2.6e-8 to 3.0e-8, so 3e-7), or a jump that does not converge, stops the chain.
4. Every Newton stage stops at its floor and no stage is restarted with other settings; the log is read at twice each stage's predicted time (written beside it, as for P1 to P3 and the rerun); the k* re-converge rule is unchanged; c23 and r are read from `kmax_rule.txt` at h23 and compared with the model above.
5. Nothing runs under 12 GB of commit headroom or when D 100000's tail fails; D 100000 keeps its cores first (BelowNormal).
6. A miss of 1 to 3 is reported with the numbers and the chain waits for you.

## 6. Cost per step on win2, beside D 100000

Measured: win2, 3 threads beside D 100000: D 253.068 99.0 min, D 259.903 and D 259.0 90 and 99 min. mm5, 4 threads: P1 72.3 min alone, P2 86.8, P3 89.0 (beside another job); the clean cost per point rose 18 to 19% from D 245.6 to 216.1 (about 0.63% per unit D); h25 adds one harmonic (about 520 to 620 s at 4 threads). The times above are mm5's alone-at-4-threads figure,
72.3 min (1 + 0.0063 (245.64 − D)), times 1.25 to 1.4 for win2's 3 threads beside D 100000 (the one pair of the same order, win2's 99.0 at D 253.068 against mm5's 72.3 at D 245.6, is 1.37; win2's 90 to 99 at D 259 against mm5's 91.8 at D 259.9 beside other jobs is 1.0 to 1.1), plus h25 from step 3. They are estimates; each step's stage times are written before its run.
Thread scaling beyond 4 is unmeasured (mm5 says so too). win2 has 20 logical cores, D 100000's tail uses about 7 (37% of the machine) and 12 or 13 are free; I would run step 1 at 4 threads, which compares with mm5's P1 to P3, and one later step at 6 to measure the scaling, since steps cost 5 to 10% more each and cannot be compared across D without a model.
Memory: commit now 77.7 of 108 GB with D 100000's tail at 49 GB working set; headroom 30 GB. One of these jobs took about 10 GB of commit (win2's D 253.068: commit 41.7 against 31.7 after it ended). One job at a time leaves 20 GB; two leave 10, below the 12 GB rule. So the chain is sequential, and overlapping a step's tail with the next step's start (as mm5 did) waits for D 100000's tail to release memory.

Totals at 3 threads beside D 100000, sequential: four steps to D 179.5, 8.5 to 9.5 h; nine steps to D 147.5, 23 to 26 h (the middle of the ranges is 9.0 and 25 h). With the degree-3 option, step 0 (about 5 minutes), then two or three solves of 2.2 to 2.8 h, 5 to 8 h.

## 7. What I ask t5 to decide

(a) First step D 206 under the recipe (section 2) or the degree-3 test first (section 4); (b) h25 by (i) or (ii); (c) 4 threads for step 1; (d) whether the chain stops at D 180 (the fourth step, or the first or second of the degree-3 option) or goes on to D 150.
