# REPORT: independent review of the ball-arithmetic count of solution 2's growing modes (#361, P13)

Branch `wip/i361-ball-review` (from 296bee7dc), written 2026-12-25 for t5. Review text: `proof/A_all_modes_ball_review.md` (120 lines).
Second implementation: `solver/inner_conv/review_mode_ball.py`, `review_mode_ball_faults.py`, data `solver/inner_conv/data/review_mode_ball_*.csv`.
Forecast and its score: `~/outballrev/forecast.md`. Paper derivations: `~/outballrev/paper.md`.

## Verdict

Lemmas T, Q, L and the program's ball logic stand: my independent head (own matrices, own Cauchy remainder, K 128 against their K 128 with another
order and precision, product tree, det-node count, adjugate resolvent bound) overlaps theirs at J 8, 20 and 30 (midpoint differences 1.1e-19, 5.9e-33, 5.9e-33) and
the counts agree (8, 10, 11). Two items are missing from (**), neither changes its closing at J 80, N 101 (float64 pipeline, the note's settings):

* **F1** the data slack is 5 times too small: a_dat 2.2e-4 should be 1.1e-3; left side 2.45e-3 instead of 1.57e-3.
* **F2** ω is not in the budget; Lemma Ω gives a_Ω ≤ 6.1e-3 (measured derivative: 1.7e-4); left side ≤ 8.6e-3 with F1.

If t5's J 80, N 101 run closes, the count of five deserves the status word **conditional**, on H1 (evolution family and compactness), H2 for sums weighted by e^(σ|μ|),
σ ≤ 0.75, and for harmonics above 131, H3's envelope (Q 0.8, times 2e4), with the float64 majorants of `mode_tail.py` as trusted code. It is not *certified*.
I read section 9's lemma statements (not the code) before steps 1 and 2: the forecast is not blind to them (the forecast lists the error spots I then looked at).

## Commits (296bee7dc..HEAD; patches in ~/outballrev/patches/)

    ee41da474 review_mode_ball: second head, count and resolvent bound in balls
    b2cfc2f16 review_mode_ball: tables of the head, majorants, slack, omega and faults
    9e48ee1d0 proof: review of the ball-arithmetic count of the growing modes

Lints from the root, all exit 0: `wrap_prose.py --since 296bee7dc`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check` (after `write`),
`check_csv_makers.py`, and `solver/proof/check_la_sites.py`. Time: started 17:31 UTC; a sprite restart (memory) at 18:27 to 18:57 killed one control run, redone.

## What I ran (exit code, decisive line)

| command (from solver/inner_conv; CENTRE ~/in361b/centre_36_m131.json) | exit | decisive line |
|---|---|---|
| `mode_cut_ball.py prop CENTRE --J=20 --N=41 --K=128 --m=40 --prec=128 --out=…` (theirs) | 0 | monodromy max entry radius 4.16e-28 (J 20); 8.96e-24 at J 30 |
| `review_mode_ball.py head CENTRE --J=20 --N=41 --K=128 --m=44 --prec=160 --theirs=… --theirsK=128` | 0 (PASS printed) | balls overlap True, midpoint difference 5.9e-33, count 10 and 10, sup\|R\| ≤ 1.56e7 |
| same, J 30 (steps run before the restart; `--load` after it) | 0 (PASS printed after the run ends; see the log) | overlap True, 5.9e-33, count 11, sup\|R\| ≤ 5.1e10 |
| same, J 8, N 20, K 32, `--want=8` | 0 | overlap True, 1.1e-19, count 8 |
| `review_mode_ball.py planted` / `--mutate=halveR` | 0 / 1 | count 3 = 3, bound 1.51e14 against sampled 1.13e14 / FAIL |
| `taylor … --m=24` / `--mutate=norem` | 0 / 1 | overlap / DISJOINT at every step |
| `head … --J=8 …` `--mutate=dropentry` / `halveR` / `circle` | 1 / 1 / 1 | overlap False / bound below node value / count 7, wanted 8 |
| `majorants CENTRE` / `--mutate=majorants` | 0 / 1 | float64/exact − 1 ≥ 9.99e-13; d −16.1183029951925 |
| `omega CENTRE --J=80` (and 40) / `--mutate=scale` | 0 / 1 | bound 3.06e5 against measured 8.59e3; a_Ω ≤ 6.10e-3 |
| `slack CENTRE --J=80 --cache=… --out=…` / `--mutate=nodl` | 0 / 1 | norm 1.02e-18 (program) 1.33e-18 (exact); entries_delta at or above exact |
| `mode_cut.py logprofile` (J 80, the section's settings) then `mode_cut.py run … --K=400` on the program's cache and the replaced one | 0 | a_dat 2.19e-4 and 1.1e-3; lhs 1.570e-3 and 2.45e-3 |
| `review_mode_ball_faults.py run --beta=3.0` / `--mutate=badbase` | 0 / 1 | table in the review §5; none exit 0, badbase: bound 1.8e-12 < true 4.1e-9 |

The runs of J 20 and J 30 (my own steps) ran under nohup, so their return code was not captured: the program returns 0 exactly when it prints PASS. A
sprite restart (memory) killed the first J 30 count; it was redone from the dumped monodromy (`--load`).

## Not done

* The full-size second implementation (J 80, N 101): cost (my steps take 8 min at J 20, about 19 min at J 30 on one core; J 80 is 60 times more).
* Δ (the tail's coupling matrix) and the allowances (SVD norms) of `mode_tail.py` were not redone in balls; the series, the entries, d and the slack were.
* No lemma for harmonics above 131 or for the e^(σ|μ|) sums (needs the certificate's weighted norm, A_all_second_nk.md §1, κ_o, κ_f).
* H1 and H3 were not proved; H3's envelope was compared with the tail review's R x^−j (2.0e-17 against 1.9e-18 at power 129) but not unit by unit.
* A real-data fault run at J 80 (the dropped cell at π is 58% of a₁ in the planted system; at J 80 `compare` would catch it only with a ball J 80 row).

## Wrong or loose in the notes

* Section 9 calls the planted system "certified end to end": its `lipschitz_allow` (SVD norms, +1e-9) and tails are float64.
* "a_dat = 2.2e-4": it is float64 rounding noise of max(e1 − e0, 0) at high powers and 0 at low powers; the H2 slack is 1.1e-3 (F1).
* The count "5" is for J ≥ 40: the heads J 8, 12, 20, 30 have 8, 11, 10, 11 multipliers outside (own counts; float64 eigenvalues agree).
* `SAFE = 1 + 1e-9` is documented for 1e7-term sums (γ = 1.1e-9); the actual sums have at most 7e4 terms.
* Lemma 5: e^{I0J} on subintervals needs μ ≥ 0 (true, μ ≥ 2.03).

## Proposed text changes for main's notes (not made)

1. A_all_modes_cut.md §9, first paragraph: "certified end to end" → "proved in balls with float64 allowances".
2. §3 (and the data row): a_dat 1.1e-3 and left side 2.45e-3 at J 80, N 101 (float64 pipeline, exact slack matrix), after the fix below.
3. Add Lemma Ω and a_Ω ≤ 6.1e-3 to (**) (left side ≤ 8.6e-3); say the log norm is covered by ω − 1e-4 because μ rises with 1/ω.
4. §2 Lemma 5: add "μ ≥ 0" (the integrals e^{I0J}, e^{I0} on subintervals).
5. Status: "numerical evidence" → "conditional" on H1, H2σ and harmonics > 131, H3 envelope, if the run closes; the count 5 is a statement for J ≥ 40.
6. Heads below J 40 have other counts (J 20: 10, J 30: 11).

Proposed diff for F1 (mode_cut_ball.py `cmd_profile` and mode_cut.py `cmd_logprofile`; `entries_delta` is in review_mode_ball.py and checked there at or above the exact matrix):

```diff
-    e1 = mt.entries(tot, rho, mt.JM); e0 = mt.entries(sto, rho, mt.JM)
-    slk = mt.block_matrix(*[np.maximum(x - y, 0) for x, y in zip(e1, e0)], nb); Mdiff = cutM + slk
+    dl = mt.slack_series(sto["Y"], dict(c=sto["c"], Z=sto["Z"]), rho)
+    slk = mt.block_matrix(*entries_delta(sto, dl, rho, mt.JM, mt.INF), nb); Mdiff = cutM + slk
```

F3 (cache against head): in `cmd_profile` store `sha256(centre file)` and `om` in `meta`; in `cmd_run` refuse when either differs.

## Proposed findings row (≤ 400 characters)

*Numerical evidence*: the ball count of solution 2's growing modes (A_all_modes_cut §9) closes with two budget items added, a data-slack matrix that float64 made 5 times too small (a_dat 1.1e-3) and ω (a_Ω ≤ 6.1e-3); left side ≤ 8.6e-3 at J 80, N 101. An independent head (own matrices, remainder, count) overlaps theirs at J 8, 20, 30. Status if the run closes: conditional on H1, H2 (σ sums, harmonics > 131), H3.

## Proposed issue comment

Independent review of the ball-arithmetic count (P13), branch `wip/i361-ball-review`: the lemmas and program hold; an independent head
(own matrices, Cauchy remainder, det-winding count, adjugate resolvent bound) overlaps theirs at J 8, 20, 30 (midpoint difference ≤ 5.9e-33 at J ≥ 20) with equal counts.
Two missing budget items, neither changes the closing at J 80, N 101: the slack matrix (a_dat 1.1e-3, not 2.2e-4) and ω (a_Ω ≤ 6.1e-3). Left side ≤ 8.6e-3.
If the full run closes, the status is conditional on H1, H2 (σ-weighted sums, harmonics above 131), H3's envelope; not certified.

| scenario | expected |
|---|---|
| J ≥ 40 head, N ≥ 91, run closes | five multipliers outside (three growing, two gauge), conditional |
| heads J 8 to 30 | 8, 10, 11 outside: not the claim |
| slack matrix by `entries_delta` | a_dat 1.1e-3 at J 80 |
| ω within the certificate's 1.37e-20 | a_Ω ≤ 6.1e-3 added |
