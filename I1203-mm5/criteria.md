# I1203-mm5 criteria: predictions and the pilot's pass and stop rules, written before any run of step 3

Written 2026-12-05 15:42 UTC by the clock, after step 1 (raw 687bd143b) and t5's approval of the amended step 3 (#1203, 2026-12-05). No run of step 3 has started.
Machine mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203

## Step 2: λ = 1/γ predicted at the grid D

`predict_lambda.py` (output `predict_lambda.txt`, exit 0) fits four families of y = ln γ to the five stored values the order names (D 3.044375,
the matched root at M′ 160, and D 3.5, 3.6, 3.7, 4.0 on the uniform grid), tests them on two held-out D, and tabulates the grid. Its three
controls fail as they must, each on its own check: `--mutate=lowfamily` (the planted quad check), `--mutate=shiftdata` (the check against the
published γ(3.05) = 0.16 ± 0.005), `--mutate=shiftheld` (the held-out bar). Planted truth runs through the same code (table below).

Held-out misses, ln(predicted γ / stored γ), D 3.15 (my own mapped root) and D 3.1 (Ecker et al.'s 512-mode value). The bar of 0.03 on the primary
law was written in the script before these were computed.

| family | D 3.15 | D 3.1 | largest |
|---|---|---|---|
| quad | +0.0340 | +0.0355 | 0.0355 |
| cubic | +0.0053 | +0.0050 | 0.0053 |
| power | -0.0123 | -0.0018 | 0.0123 |
| offset | +0.0466 | +0.0502 | 0.0502 |

The primary law is the cubic (smallest largest miss). The predictions (the grid's D 3.1 and D 3.05 have outside references: Ecker's λ 4.9857 at
D 3.1 is a held-out value, so the D 3.1 row is not blind; D 3.3, 3.2 and 3.075 are):

| D | quad lam | cubic lam | power lam | offset lam | primary gamma | primary lam | lam spread over families (min to max) | band exp(+-3S), S 0.0100 |
|---|---|---|---|---|---|---|---|---|
| 3.3 | 3.5091 | 3.5560 | 3.6577 | 3.4918 | 0.281213 | 3.5560 | 3.4918 to 3.6577 | 3.4509 to 3.6643 |
| 3.2 | 3.9136 | 4.0061 | 4.1034 | 3.8760 | 0.249622 | 4.0061 | 3.8760 to 4.1034 | 3.8877 to 4.1281 |
| 3.1 | 4.8118 | 4.9608 | 4.9948 | 4.7416 | 0.201582 | 4.9608 | 4.7416 to 4.9948 | 4.8141 to 5.1118 |
| 3.075 | 5.2819 | 5.4206 | 5.4194 | 5.2118 | 0.184482 | 5.4206 | 5.2118 to 5.4206 | 5.2604 to 5.5857 |
| 3.05 | 6.0684 | 6.1183 | 6.0798 | 6.0399 | 0.163444 | 6.1183 | 6.0399 to 6.1183 | 5.9375 to 6.3046 |

- The band is exp(±3S) with S = 0.0100, the larger of the primary law's largest held-out miss (0.0053) and 0.01. A measured λ inside the band is
  "consistent with the law"; outside it, "the law fails at this D". That reads the law. It is a finding, not a failure of the run, and moves no pass line.
- "Spread over families" is a spread over fit choices, not an error bar. The band is a scale from held-out misses, not an enclosure.
- D 3.05 lies 0.0056 above the fitted D 3.044375, so every family agrees there to about 1%: the pilot tests the pipeline against an answer known to
  a few percent, not the law. D 3.3 to 3.075 are where the law is tested.

Planted truth (the cross-family table: largest |ln miss| over the grid and held-out D when the truth is the row's family and the column's is fitted;
the diagonal must be below 1e-9, 1e-6 for offset):

| truth \ fit | quad | cubic | power | offset |
|---|---|---|---|---|
| quad | 1.67e-15 | 2.00e-15 | 4.74e-02 | 1.47e-02 |

The cubic fits every row's truth to 4.3e-3 or better, which is why it is the primary law. A truth outside these four families is not covered. Step 4's
fits (power law, γ₀ + b ε^q, exponent spread over fit choices) get their own criteria file before they run.

## Step 3, the pilot at D 3.05 (amended, approved by t5)

Order of work, in the folder, each step's exit and wall time logged:

0. Environment. The interpreter is the one whose selftests pass: `tau_map_gain.py selftest` (exit 0) and `--mutate gp` (exit 1);
   `mode_matched.py toy` (0) and `toy --mutate=shift` (1); `mode_matched_bracket.py selftest` (0) and `--mutate=shift` (1);
   `mode_matched.py planted` on the D 3.044375 M′ 96 state (raw `I1072-dh370/states3/tmap_tmap_tmap_lowDhm_x0.000157-0.975_D3.0444_M384_L0.4_M160_s1.9635_L0.4_M128_s1.9635_L0.4_M96_s1.9635.npz`) (0) and with `--mutate=shift` (1). A build on this machine (NEON) is
   also checked against win2's stored D_m at that state: two evaluations, λ 6.3 and 6.4, signs −1 and +1, ln|det| within 1e-6 of
   `I1078-win2/scan_m96.jsonl` (the same layout and plan; a mismatch is reported, not tuned away).
1. The mapped state: from the uniform M 384 state `lowDhm_x0.000157-0.975_D3.0500_M384.npz` (the family #1033 used at D 3.0444), `tau_map_gain.py solve`
   at L 0.4, M′ 160, then M′ 128 from it, then M′ 96 from that (#1072's step 3b and 3c order), with the s0 the tool picks. Read its `stored` meta first.
2. D_m and D_out at M′ 96: a sign scan with `mode_matched.py det --match=valley --both`, then the root in the sign-change bracket with
   `mode_matched_bracket.py root --seed=<scan>`; D_out's root by `mode_matched.py root --both` only if D_out's pivot ratio passes the gate.
3. D_m's root at M′ 128 in a bracket of ±1e-3 around the M′ 96 root.
4. `accept_step3m.py` on every root record (written before step 2 runs, with its own mutations; see below).

### Pass rules for each root (the amended `accept_step3`)

A root passes only when all of these hold, each read from the records by the script, not from the log:

| # | check | bar |
|---|---|---|
| 1 | the signs of every evaluated D_m, sorted by λ, change exactly once | 1 change |
| 2 | every determinant's double-double LU pivot ratio (smallest pivot over the largest) | above 1e-20 |
| 3 | the root lies inside the bracket that holds the one sign change | in it |
| 4 | |F| on the state's own outward plan | below 1e-27 |
| 5 | where D_out passes check 2, the γ of its root against D_m's | within 1e-8 |
| 6 | γ = 1/λ in the record | to 1e-15 |

Logged beside them, not a pass rule: F_m, |F| on the matched plan (win2's own bar 1e-27 was missed 2.6 to 24 times at D 3.044375); the number of
determinants; the M′ change of γ, named a resolution change and not a bound; λ against the band above.
Controls, each of which must make the script exit 1: #1072's D 3.0444 record (pivot ratio 3.2e-37, raw `I1083-dh370/four_out.jsonl`) fed as a determinant
(check 2); a record with a second sign change planted (check 1); a root moved outside its bracket (check 3); γ + 1e-9 (check 6). The three mutations of
#1072's `accept_step3.py` are kept and rerun.

### Stop rules (any one ends the pilot at that point and I report; I do not try a variant without a stated reason)

| # | condition | action |
|---|---|---|
| S0 | a step-0 exit differs from the one stated | stop, report |
| S1 | a solve of step 1 does not converge, or the chain takes more than 4 h | stop, report the record |
| S2 | the state's |F| on its own outward plan is not below 1e-27 | stop, report; F_m above 1e-27 is logged and does not stop the pilot, but the other D wait for t5 |
| S3 | a determinant's pivot ratio is not above 1e-20 | that point is rejected; the search stops there; report the D at which D_m loses resolution |
| S4 | the scan over λ in [0.8, 1.3] times the primary prediction (6.1183) shows no sign change | widen once to [0.6, 1.6] times, because the law may miss by more than the band; if there is still not exactly one change, stop and report the scan |
| S5 | the M′ 96 root lies outside the band [5.9375, 6.3046] | stop after M′ 96, report; M′ 128 is not run on a suspect root |
| S6 | D_out passes the gate and its γ differs from D_m's by more than 1e-8 | stop, report |
| S7 | |γ(M′ 128) − γ(M′ 96)| exceeds 1e-6 (35 times the 2.9e-8 at D 3.044375) | report as a resolution change, and the other D wait for t5 |
| S8 | the first determinant's wall time times the number of determinants planned exceeds 12 h | stop, report the estimate |

One message to t5 after the pilot (or at the first stop), with the table of roots, the checks, the controls' exits and F_m.
The other D (3.3, 3.2, 3.1, 3.075) wait for t5's reply to that message. Their states come from the stored uniform states of `hp/data/lowD_states/`
and from raw T82-win and I1070-*, which I read before asking for them.

## Cost, from stored records (not a promise)

`mode_matched.py four` at M′ 96, 6 threads: about 295 s per determinant on win2 and 3160 s for four on dh370 (`I1078-win2/README.md`,
`I1083-dh370/README.md`). A determinant's cost grows as M′³, so about 2.4 times that at M′ 128. A 37-point scan at M′ 96 is about 3 h at those rates;
the pilot's scan has fewer points. mm5 times are measured at step 0 and replace these.
