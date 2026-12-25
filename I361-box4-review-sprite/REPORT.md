# REPORT: independent review of the box certificate for D = 200 to 299.6 (#361, P10)

Written 2026-12-25, by Claude (the reviewer) on the sprite for t5. Start 12:02 UTC, end about 13:25 UTC (cap 17:02).

## Verdict

**The claim stands for every real D in [200, 299.6]**: for every real e in [21/6250, 1/198] the all-harmonics equations have one
solution within 7.1×10⁻¹³ of the center polynomial. I found no wrong bound. Every bound I computed myself (the join, the
high harmonics, the high powers, the center residual, Lemma 2, the end values, the join to the third range) is at most the
program's number. Nothing fails near D = 200, so there is no D down to which only a part stands.

What I could not reproduce needs the inverses `X.npy` (not stored): the 5148 near columns at the nodes (0.8261), the
ellipse bound B (3.48×10¹⁰ for ϱ = 5) and the constant C. They are the program's numbers in my checks, and I say where.
Slack: Z has 4.1%; ε of the near columns could be about 4 times larger, or C up to 5.8×10¹⁰ (10.2 times its value).
For C I took second differences of cZ along 5 directions: |X′A|·|G″| = 1.7×10⁶ to 5.0×10⁶ against 5.66×10⁹ (a lower
estimate, not a bound).

Findings, ranked (wrong bound / gap in the argument / wording). None is a wrong bound, none changes the verdict.

1. **gap in the argument.** The join at e = 21/6250 (box34-join.log) uses the third range's polynomial *rebuilt* from its 10
   recomputed centers. Its ω coefficients differ from the certified ones in `data/nk_box3.json` by up to 2.3×10⁻¹⁸, and the
   certified Y is not stored, so the distance between the rebuilt and the certified center is not bounded from files. The
   join has room for 6.0×10⁻¹¹ (centers 3.45×10⁻²⁰ apart), so it is harmless; the text should say that the join is to the
   rebuilt polynomial, or the certified Y should be stored.
2. **wording.** A_all.md section 7 says the 2% margin on q "is measured by `nk_box.py margin` (running; no result yet)". No
   margin log exists for range 4. The code asserts E's ball has radius below 10⁻⁹ (`nk_point.py` line 73) and below 10⁻² in the
   moved frames of the weighted norms (line 184). On a ball of radius 10⁻² q rises by at most a factor 1.00092 in my own
   weighted norms at nodes 0 and 54 (`review_box4.py margin2`), by 1 + 10⁻¹² at 10⁻⁹ (`margin`). So the 2% is ample. I
   started the author's `margin` on node 0 (1 process, 4.5 GB cap): not finished after 18 minutes, stopped.
3. **wording.** Section 7 and its table at the top of A_all.md have no entry for range 4 (text below).

## The branch

`wip/i361-box4-review`, from 79c120652. After each commit I ran `git format-patch 79c120652..HEAD -o ~/out361box4rev/patches/`.

| commit | what |
|---|---|
| 6f7cefb1f | review_box4.py: the join from section 7 by an independent code |
| c413eec77 | coverage of the box by the 55 neighborhoods; own residual of the center (review_box4_fields.py) |
| 4b16bcc9d | wide bound, end, delta, join34, curvature probe |
| 896b3986c | join against the log, centers, cache of the wide bound |
| d7ef5d7f3 | Lemma 2 verdict, planted faults |
| 9e2525bc2 | record and margin checks |
| f93e69034 | proof/A_all_box4_review.md (139 lines) |
| 5dd5b1253 | SOFTWARE.md's folder list, from `make_doc_index.py write` |

Not edited: the author's files, README.md, the papers. `~/out361box4rev/`: forecast.md (scored), runcheap.log, runslow.log,
wide_cache.jsonl (the 33 points of the high-harmonic check), center*.log, curv.log, margin0.log (the stopped author run).

## Commands, exit codes, decisive lines

All from `solver/inner_conv`, `~/venv/bin/python`, IN = the unpacked raw-data folder, JOIN = IN/join/box4. Under `nice -n 10`;
at most 4 processes (the pools use 3 or 4, the margin run 1 beside a pool of 3). Full lists: runcheap.log, runslow.log.

| command | exit | decisive line |
|---|---|---|
| `review_box4.py join JOIN IN/box4-join.log` | 0 | near 0.9589, X′F 1.460e-14: mine = the program's (ϱ 5, d 18, ε 4.6e-03, factor 1.148; d 37, ε 8.2e-17, factor 2.034); with each node's τ_F mine is 1.253e-14 |
| `... --mutate=nofactor` / `dropnode` / `endpoint` | 1 / 1 / 1 | mine 0.8265 DIFFERENT / sample 0 is missing / sample 0 is not node 0 of the box |
| `... --mutate=cosround` | 0 | the rounding term moves Z by 2×10⁻⁶: not detectable |
| `review_box4.py cover JOIN` | 0 | 55 nodes, exact; smallest g/need − 1 = 1.00e-9; lowest s covered −1.001222 |
| `... --mutate=gap` / `dropnode` / `endpoint` | 1 / 1 / 1 | GAP / sample 0 is missing / not node 0 of the box |
| `review_box4.py centres JOIN IN/centres/box4` | 0 | the polynomial equals the 12 centers to 2.60e-32; `--mutate=centre`: exit 1, 1.86e-01 |
| `review_box4.py center JOIN 90 135` | 0 | \|F\| = 8.73e-16 (D = 200), 8.66e-16 (D 202.35), 7.99e-16 (D 226.27), 6.96e-16 (D 283.34), below 5.54e-15 |
| `... --mutate=omega` | 1 | \|F\| = 5.56e-09 |
| `review_box4.py wide JOIN 90 130 CACHE 0,1,2,3,4,10,20,30,40,48,54` | 0 | 33 points, none above; node 2 (D 200.34): wide 0.9174 against 0.9499; node 54: 0.6974 against 0.6999 |
| `... --mutate=wrongnode` | 1 | ABOVE (the value of node i+20) |
| `review_box4.py end JOIN 5.66e9` | 0 | R + (Z−1)r + Cr²/2 = −1.32e-14, Z + Cr = 0.9629 (the program's R); Δ(200) = 1.695088752462 ± 5.21e-13, Δ(6292/21) = 1.678214217364 ± 8.07e-13 |
| `... --mutate=end`, and C = 7e10 | 1, 1 | Lemma 2 FAILS |
| `review_box4.py delta JOIN ../../hp/data/delta_all.csv` | 0 | 224 rows with D in [200, 6292/21], 0 outside; largest diff/allowed 5.7e-07 |
| `... --mutate=csvshift` / `endpoint` | 1 / 1 | 224 outside |
| `review_box4.py join34 JOIN IN/box3 0.8825 1.95e9 2.45e-12 7.11e-13` | 0 | centers 3.45e-20 apart, one zero within 6.0e-11: one solution on both boxes |
| `... --mutate=shift` | 1 | NOT JOINED |
| `nk_box_record.py 4 JOIN 55 ... --check` | 0 | the stored record and rows are what the run gives |
| `... --check --mutate=z` | 1 | ARE NOT |
| `review_box4.py record JOIN data/nk_box4.json data/nk_box_nodes.csv IN IN/logs/code` | 0 | 55 rows, Z, C, radius, controls (22773, 331978) and the 3 sha256: 0 differences; `--mutate=row`: exit 1 |
| `review_box4.py curv JOIN 4.58e5 5.66e9 90 135` | 0 | \|X′A\|·\|G″\| from 1.7e6 to 5.0e6, below 5.66e9 |
| `review_box4.py margin JOIN 1e-9` | 0 | ratio 1.000000000 against 1.02; `--mutate=margin`: exit 1 |
| `review_box4.py margin2 JOIN 1e-2 90 130` | 0 | largest rise of q 1.000921381 (nodes 0 and 54, 31 weights); `--mutate=margin`: exit 1 |
| `margin_one.py` (author's `nk_box.margin`, node 0) | killed at 18 min | no result |
| `wrap_prose.py --since 79c120652`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `solver/proof/check_la_sites.py` | 0 each | |
| `check_csv_makers.py` | 1 | 2 FAILs (`theorem_A_frequencies.csv`, `trunc_cut.csv`), the same 2 at 79c120652; I added no CSV |

## Not done

- The 10 columns of 1 − AF′, the near columns at the nodes (0.8261), B (ellipse), |X′A|, R at the nodes and C itself: they need
  `X.npy`, which is not stored. I did not replace them by weaker checks. My bound for the high harmonics uses the stored |X′A|
  of the sample; my Lemma 2 uses the program's C.
- The `margin` run of the author's program (finding 2).
- The high-harmonic check covers nodes 0–4, 10, 20, 30, 40, 48 and 54 (33 points), not all 55 cells; the value falls with D
  and the smallest ratio (0.3%) is at the last node, which is covered.
- My field norms are of the truncated window (j ≤ 130, |μ| ≤ 90), in float64 raised by 10⁻⁹; weights σ ≤ 1.2, x ≤ 1.3.
  They are a check of the program's numbers, not a second certificate.
- The third range's own certificate and the second program (D ≥ 240.1) were not re-reviewed.

## What is wrong or stale in the notes

- A_all.md section 7: the margin sentence (finding 2); no range-4 paragraph; the table at the top says D ≥ 299.6.
- The join to the third range is to a rebuilt polynomial (finding 1).
- The raw folder's README counts 225 rows of the comparison; 224 rows are in D [200, 6292/21] plus the program's single-D
  certificate at D = 200. Not an error.

## Text proposed (not applied)

In A_all.md, row of the table at the top: "one solution near the center at every real D ≥ 200 and at D = ∞ (section 7)", reviews
"…, [A_all_box4_review.md](A_all_box4_review.md) (D 200 to 299.6)". In section 7, replace the margin sentence by: "`nk_point.py`
stops unless E's ball has radius below 10⁻⁹ (10⁻² in the moved frames), and q rises by less than 0.1% on it (A_all_box4_review.md); `nk_box.py margin` has
not been run." After the third box:

> **The fourth box, [21/6250, 1/198], every D from 200 to 6292/21 = 299.6.** K = 12, J 76, M 31, center 130, 71, M₂ 131,
> dN 170, d₁ 28, 55 nodes (`data/nk_box4.json`). Near columns and ω: 0.8263 at the nodes, 0.9589 on the box; high powers 0.6959;
> high harmonics 0.9499 (largest near D = 200.2); X′F 5.54×10⁻¹⁵ at the nodes, 1.46×10⁻¹⁴ on the box. C = 5.66×10⁹ and
> r = 7.11×10⁻¹³, so Δ(200) = 1.695088752462 ± 5.2×10⁻¹³ and Δ(6292/21) = 1.678214217364 ± 8.1×10⁻¹³. Controls: `--mutate=center`
> gives Z = 22773 and `--mutate=inverse0` Z = 331978 (exit 1). At D = 6292/21 the center is 3.5×10⁻²⁰ from that of the third box,
> whose zero is the only one within 6.0×10⁻¹¹ (`box34-join.log`; the third box's polynomial there is rebuilt from recomputed centers).
> Reviewed in [A_all_box4_review.md](A_all_box4_review.md).

## Proposed findings row (380 characters; status word: certified)

P10, box certificate for D = 200 to 299.6 (#361): *certified* (nk_box.py, nk_point.py, nk_fixed.py), one solution within 7.1e-13 of the center polynomial, Z 0.9589. Reviewed independently (A_all_box4_review.md): join, cover, high-harmonic bound, center residual, Lemma 2, record by other code; no wrong bound. Not reproduced without X.npy: near columns at nodes, ellipse B, C.

## Proposed issue comment (#361)

Independent review of the box certificate for D = 200 to 299.6 (P10), branch `wip/i361-box4-review` (proof/A_all_box4_review.md,
solver/inner_conv/review_box4.py). The claim stands for every real D in [200, 299.6]. My own code gives the same join
(near columns 0.9589, X′F 1.46e-14 with the program's τ_F), covers the 55 cells in exact fractions (smallest margin 1e-9),
bounds the high harmonics below the program's value at all 33 points tried (nodes 0–4, 10, 20, 30, 40, 48, 54, at the node and
the two ends of its neighborhood; 0.9174 against 0.9499 at D = 200.34, 0.6974 against 0.6999 at the last node), and finds F at the
center polynomial at 8.7e-16 (D 200) to 7.0e-16, below the program's R. Lemma 2 holds with my Z; C could be 10 times larger.
Δ(200) and Δ(6292/21) are as claimed, and 224 rows of delta_all.csv agree. nk_box_record.py `--check` exits 0, `--mutate=z`
exits 1. Not reproduced (X.npy is not stored): the near columns at the nodes, the ellipse bound B and C. Findings: (1) the join to
the third range is to a rebuilt polynomial (ω differs from the certified one by 2e-18; room 6e-11); (2) the 2% on q has no margin
log, closed by the assert ε < 1e-9 and a bound; (3) A_all.md has no range-4 paragraph. Planted faults (a factor left out, a node
dropped, a wrong node's bound, the end moved by 1e-9) all exit 1.
