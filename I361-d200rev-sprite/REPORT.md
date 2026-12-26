# REPORT: independent review of section 16 of the second box program (#361, P2), D 200 to 240.1

Started 2026-12-26 05:00 UTC, written at 06:15 UTC. Sprite, x86-64 Linux, python-flint 0.9.0, FLINT 3.6.0. Branch
`wip/i361-d200-review` from 12a89e8e9. The review note is `proof/A_all_box_second_d200_review.md` (149 lines).

## Verdict

**The claim stands for every real D >= 200.** All 52 intervals close, the ends touch from 0 to 1/198 as exact fractions, and
all 51 joins hold (my own evaluation of the centers). I found no wrong bound. I found five gaps in the argument and seven
wordings; none moves a number, and each is covered by margin at the settings used. No interval fails, so there is no D below
which the rest stops standing. Lemma 10 is true (proved again) and `Wide.consts` is its only use in the new program.

Ranked (details in section 8 of the note):

| rank | # | finding |
|---|---|---|
| gap | G1 | `lebesgue` takes Markov's inequality for Σ\|ℓᵢ\|, not a polynomial; bound 2.36944, true max 2.36186 (4×10⁶ points) |
| gap | G2 | records name base_sha256 18a11536 = CRLF form of `nk_box_second.py` a3dba206; `cover` pins no base; `ACCEPTED` has a 16-character prefix no record carries; 2 of 3 repeats made with earlier files |
| gap | G3 | `run_interval`'s cache key omits KDEG, PA, group |
| gap | G4 | the author's controls ran at J = 60, PA = 3; none reaches PA = 7 or J >= 72 (mine do) |
| gap | G5 | section 11 names Apple Accelerate; the records are OpenBLAS on x86-64 Windows |
| wording | W1-W7 | sections 2, 7 (Lemma 4), 15, 16 (A_B), the status line, the CSV columns, `lowdiag.py` (diff below) |

## Branch

```
2274d8ecf proof: record the column scans of all three intervals in the review
e2871f226 proof: review the second box program's range to D = 200
050bee2b1 nk_box_second_d200_sample: add the column scan, Lemma 1 on the disc
019a2ab3a nk_box_second_d200_disc: add the complex-disc test and the column scan
177739592 nk_box_second_d200_sample: add point, field and interpolation checks
7658ebbf0 nk_box_second_d200_check: add the assembly check and the grouping test
```

Patches: `~/outd200rev/patches/`. Scripts, all in `solver/inner_conv`, all run from there:

- `nk_box_second_d200_check.py`: `cover` (the assembly of step 5), `z2` (Z₂ and Lemma 7 again), `delta` (stored Δ), `csv`,
  `lemma10`, `lemma1q`. No import of the program.
- `nk_box_second_d200_sample.py`: `sample` (residual and 20 columns at an exact e), `scan` (every column), `interp`,
  `fielderr`, `lebesgue`, `selftest`, `node`. Imports `nk_box_low_check.py` (the earlier review's code, no program code).
- `nk_box_second_d200_disc.py`: M of Lemma 4 on the complex disc, float64 complex route (`selftest` against fixed point).
- `nk_box_second_d200_groups.py`: imports both programs; runs `near()` of each on a small block.
No CSV was added. None needs an 80-bit longdouble. `make_doc_index.py write` also changed `SOFTWARE.md`'s folder list (one line), as the lint asks.

## Forecast scored (`~/outd200rev/forecast.md`)

Wrong on the grouped `near()` (no slip: tail, interp, node bit identical, block and rounding within 0.3 % of the program's
rounding allowance). Right on Lemma 10 (wording only), on Z 0.9152 against the quoted 0.9153 (rounded up by convention).
Wrong on the column (J + 1, 1): 0.85 to 0.877 of its bound, not 0.93 to 0.99. Time for step 6: 13 minutes per interval, not hours.

## Commands (exit code, decisive line; logs in `~/outd200rev`)

| command | exit | decisive line |
|---|---|---|
| `check cover --parts=P` (52 records, 8 centers, `--cover=cover.json`) | 0 | [0, 1/198] by 52 intervals: covered, each closes, neighbours join; joins 5.5×10⁻⁶ of the program's |
| `check cover --mutate=gap / Z / join / endpoint / disc` | 1 each | gap or overlap at 53/17000; parts do not give Z_near; NOT SHOWN; not the k-th of cut; Lemma 10's disc condition fails |
| `check lemma10` / `--mutate=left` | 0 / 1 | largest multiplier 0.99991 / 1295 |
| `check z2 --at=21/5000,3329/742500,7079/1485000,209/50000` / `--mutate=norm` | 0 / 1 | Z2 within 1.0×10⁻⁶; Z_far_j within 2×10⁻¹² |
| `check delta` / `--mutate=shift` | 0 / 1 | 266 rows inside (52 above 21/5000, within 0.012); 416591 radii outside |
| `check csv` / `--mutate=stale` | 0 / 1 | the CSV agrees with the records |
| `check lemma1q` | 0 | q at ρ 0.423, at 1.1ρ 0.900 on the top interval |
| `groups --trim=30:41` / `--mutate=skip` | 0 / 1 | every column agrees to 10⁻⁶ plus the allowance; FAILS |
| `sample selftest` / `--mutate=drop` | 0 / 1 | chunked block equals unchunked (1.2×10⁻¹⁹); --- /home/sprite/wd200rev/proof/A_all_box_second.md	2026-12-26 05:00:16.067692733 +0000
+++ note_new.md	2026-12-26 05:54:31.727597885 +0000
@@ -8,7 +8,7 @@
 program of the reviewer's own: [A_all_box_low_review.md](A_all_box_low_review.md). No wrong bound; two of the 32
 intervals were made again, and the J = 72 intervals were not (the program needs 11.2 GB). Section 15 carries it on to e
 = 21/5000 (D = 240.095) and was reviewed once ([A_all_box_49_review.md](A_all_box_49_review.md)). Section 16 carries it
-on to e = 1/198 (D = 200); it has not been reviewed.
+on to e = 1/198 (D = 200) and was reviewed once ([A_all_box_second_d200_review.md](A_all_box_second_d200_review.md)).
 
 Sections 1 to 12 were worked out, and the verdict printed, without reading section 7 of [A_all.md](A_all.md), its
 programs or their reviews; section 13 compares the two. The equations are those of section 1 there, and the starting
@@ -63,7 +63,7 @@
 exactly one formal solution, built power by power.
 
 **Constants.** Let d ≥ ‖𝒟‖, ε ≥ |e|, ε₁ ≥ |e₁|, β ≥ ‖B‖, κ ≥ ‖𝒟/(1−e)‖, and γ ≥ sup 1/(ρ|2p+2+iμω|). For real e and ω,
-d = 1, β = 1/ρ, κ = 1/(1−e), γ = 1/(2ρ). For complex arguments they are those of section 7.
+d = 1, β = 1/ρ, κ = 1/(1−e), γ = 1/(2ρ). For complex arguments they are those of section 7, or on a disc with R ≤ m those of Lemma 10 (section 16).
 
 **Lemma 1 (enclosure of c, E, Z).** Let c̄, Ē, Z̄ be any finite arrays, P̄ = (Y² + euZ̄²)/2, and define the defects
 
@@ -225,7 +225,7 @@
 e_r)/(1−q) and, for the direction ω, w = ω̄₀(1−q). The norms of Ȳ, c̄, Ē, Z̄ and of the defects are bounded by Σ‖kth
 coefficient‖rᵏ.
 
-**Lemma 4 (analyticity).** If q < 1 and ε₁(2J+4) < 1, then for every unit h the vector g(t) = P DΦ(x̄(t), e(t)) h is
+**Lemma 4 (analyticity).** If q < 1 and either ε₁(2J+4) < 1 or the disc satisfies Lemma 10 (section 16), then for every unit h the vector g(t) = P DΦ(x̄(t), e(t)) h is
 analytic on |t| ≤ r, and ‖g‖ ≤ M, where M comes from Lemmas 1 and 3 with the constants above.
 
 *Proof.* The rows p ≤ J are a finite recursion, rational in t. Its denominators are 1 − e, 1 + e₁(2p+2) with p ≤ J+1,
@@ -364,7 +364,7 @@
 
 python-flint: fmpz_poly for the exact integer convolutions, fmpq_mat for the exact inverses of the Vandermonde
 matrices, arb for the final test. The defects of section 6 are exact: the center is dyadic and every product is taken in
-integers. The rest is float64 through numpy and Apple Accelerate. Matrix products carry the standard bound
+integers. The rest is float64 through numpy and Apple Accelerate (OpenBLAS on the x86-64 Windows machine of section 16). Matrix products carry the standard bound
 |fl(MN) − MN| ≤ γ_n|M||N|, which assumes a conventional product and IEEE arithmetic. Recursions and sums of
 nonnegative numbers are taken up by a factor that covers their rounding. The recursion for dΦ is linear in its states
 (dE, dc, dZ, dP) and the fields are inputs, so each term of a result follows one chain of operations, and n counts the
@@ -679,7 +679,7 @@
 with the trusted code of section 11). Over all 49 intervals r_min is at most 3.29×10⁻¹² and r_max at least 1.31×10⁻¹²,
 on different intervals.
 
-**Where it stops.** Z at the near column (67, 1) is at most 0.96671, on [81/20000, 41/10000]. On the last interval it is
+**Where it stops** (superseded: section 16 passes this limit, by Lemma 10). Z at the near column (67, 1) is at most 0.96671, on [81/20000, 41/10000]. On the last interval it is
 0.9663, where (1 − Z)² = 1.1×10⁻³ against 2Z₂Y₀ = 6.7×10⁻⁴. Their ratio falls from 3.0 to 1.7 over the last five
 intervals, and a fit puts it at 1 near e = 0.00426, so little is left on this setting. Two limits lie ahead, and
 Lemma 1 on the complex disc is the first. Its contraction constant grows with J and with e_r, the largest e the disc
@@ -815,7 +815,7 @@
 | 8.5×10⁻⁵ | 7.9×10⁻² | 2.2×10⁻⁶ | 7.9×10⁻⁸ |
 | 1.7×10⁻⁴ | 1.2 | 1.4×10⁻⁴ | 7.9×10⁻⁸ |
 
-(`patest.py` and its log in the raw folder). So the new intervals take `--pa=7`, which only adds terms to A_B; Lemma 3
+(`patest.py` and its log in the raw folder). So the new intervals take `--pa=7`: A_B is the interpolant of the inverse at 8 nodes. Lemma 3
 holds for any matrix polynomial.
 
 **Run** from `solver/inner_conv`, with `Q` of section 15:
@@ -856,7 +856,7 @@
 and at the two ends between the three intervals. `cover` over all 52 intervals finds one unbroken range [0, 1/198].
 **So for every real e in [0, 1/198], that is every real D ≥ 200, the system of section 1 has a real solution within
 r_min of the center of each interval that holds e, the only one within r_max of it, and it is one family in e**
-(*certified*, with the trusted code of section 11 and Lemma 10; not reviewed). Over all 52 intervals r_min is at most
+(*certified*, with the trusted code of section 11 and Lemma 10; reviewed once). Over all 52 intervals r_min is at most
 3.29×10⁻¹² and r_max at least 1.31×10⁻¹².
 
 **What limits each part.** Z is from a column beside the block, at (J+1, 1), on all three intervals; the block columnsERS |
| `sample sample` at 3 random e, 6 ends (`--box4=data/nk_box4.json`) | 0 | largest ratio 0.848 to 0.877, (J + 1, 1); ω within 2.2×10⁻¹⁶ of box4 |
| `sample sample --mutate=noinv` / `stale` (top interval) | 1 / 1 | a value is above the record's bound |
| `sample scan` top interval at 1/198 and at the upper end of the other two (`scan_0_b`, `scan_1_b`) | 0 | 3773 / 3405 / 3589 near, 468 far-power, 1558 / 1406 / 1482 far-harmonic columns below bounds; ratios 0.8755 to 0.8773 |
| `sample interp` (first, top) / `--mutate=drop` | 0 / 1 | 1.1×10⁻⁴, 0.9×10⁻⁴ of the allowed error; 1.9×10⁸ |
| `sample fielderr` (3 intervals) | 0 | true field errors 0.1 to 10 % of eps_low and eps_all |
| `sample lebesgue --n=9` | 0 | grid bound 2.369439, maximum on 4×10⁶ points 2.361857 |
| `disc disc --fields` (3 intervals, 15 points each) / `--mutate=bound` | 0 / 1 | largest 0.059 of M; E error on |t| = r 1.8×10⁻¹¹ of 2.7×10⁻¹⁰; 1.45 |
| `disc selftest` | 0 | float complex route against fixed point 1.0×10⁻¹⁵ |
| `disc disc --left` | 0 | at e = −0.01236 (multiplier ×1000) the norm is 0.053 of M: M is loose |
| `wrap_prose.py --since`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check` (after `write`), `check_la_sites.py`, `check_csv_makers.py` | 0 | all pass |

`/usr/bin/time` is not installed; one benchmark was rerun without it. One command was declined by the permission check: removing the old patch files (`rm patches/*`) before writing them again. I stopped that line; `git format-patch` overwrites the six files, and the folder holds six patches for six commits.

## Not done

No interval was run again (5.2 GB and two hours; the sprite has 8 GB shared). M of Lemma 4 on the complex disc was tested at 15
points of each disc, not recomputed, and cannot see Lemma 10 (M is 17 times above the sampled norms); the proof of Lemma 10
and the multiplier check carry that. The sections 12 to 15 intervals were not recomputed. Y₀ was reproduced from its parts
and Z₂ from the centre's norms, but the dominant part of Y₀ (Lemma 1's error bound on the slaved fields) only against the
true errors at points (`fielderr`), not as a bound.

## Anything wrong in the notes

Nothing that changes a verdict. Proposed text (nothing was edited):

```diff
--- /home/sprite/wd200rev/proof/A_all_box_second.md	2026-12-26 05:00:16.067692733 +0000
+++ note_new.md	2026-12-26 05:54:31.727597885 +0000
@@ -8,7 +8,7 @@
 program of the reviewer's own: [A_all_box_low_review.md](A_all_box_low_review.md). No wrong bound; two of the 32
 intervals were made again, and the J = 72 intervals were not (the program needs 11.2 GB). Section 15 carries it on to e
 = 21/5000 (D = 240.095) and was reviewed once ([A_all_box_49_review.md](A_all_box_49_review.md)). Section 16 carries it
-on to e = 1/198 (D = 200); it has not been reviewed.
+on to e = 1/198 (D = 200) and was reviewed once ([A_all_box_second_d200_review.md](A_all_box_second_d200_review.md)).
 
 Sections 1 to 12 were worked out, and the verdict printed, without reading section 7 of [A_all.md](A_all.md), its
 programs or their reviews; section 13 compares the two. The equations are those of section 1 there, and the starting
@@ -63,7 +63,7 @@
 exactly one formal solution, built power by power.
 
 **Constants.** Let d ≥ ‖𝒟‖, ε ≥ |e|, ε₁ ≥ |e₁|, β ≥ ‖B‖, κ ≥ ‖𝒟/(1−e)‖, and γ ≥ sup 1/(ρ|2p+2+iμω|). For real e and ω,
-d = 1, β = 1/ρ, κ = 1/(1−e), γ = 1/(2ρ). For complex arguments they are those of section 7.
+d = 1, β = 1/ρ, κ = 1/(1−e), γ = 1/(2ρ). For complex arguments they are those of section 7, or on a disc with R ≤ m those of Lemma 10 (section 16).
 
 **Lemma 1 (enclosure of c, E, Z).** Let c̄, Ē, Z̄ be any finite arrays, P̄ = (Y² + euZ̄²)/2, and define the defects
 
@@ -225,7 +225,7 @@
 e_r)/(1−q) and, for the direction ω, w = ω̄₀(1−q). The norms of Ȳ, c̄, Ē, Z̄ and of the defects are bounded by Σ‖kth
 coefficient‖rᵏ.
 
-**Lemma 4 (analyticity).** If q < 1 and ε₁(2J+4) < 1, then for every unit h the vector g(t) = P DΦ(x̄(t), e(t)) h is
+**Lemma 4 (analyticity).** If q < 1 and either ε₁(2J+4) < 1 or the disc satisfies Lemma 10 (section 16), then for every unit h the vector g(t) = P DΦ(x̄(t), e(t)) h is
 analytic on |t| ≤ r, and ‖g‖ ≤ M, where M comes from Lemmas 1 and 3 with the constants above.
 
 *Proof.* The rows p ≤ J are a finite recursion, rational in t. Its denominators are 1 − e, 1 + e₁(2p+2) with p ≤ J+1,
@@ -364,7 +364,7 @@
 
 python-flint: fmpz_poly for the exact integer convolutions, fmpq_mat for the exact inverses of the Vandermonde
 matrices, arb for the final test. The defects of section 6 are exact: the center is dyadic and every product is taken in
-integers. The rest is float64 through numpy and Apple Accelerate. Matrix products carry the standard bound
+integers. The rest is float64 through numpy and Apple Accelerate (OpenBLAS on the x86-64 Windows machine of section 16). Matrix products carry the standard bound
 |fl(MN) − MN| ≤ γ_n|M||N|, which assumes a conventional product and IEEE arithmetic. Recursions and sums of
 nonnegative numbers are taken up by a factor that covers their rounding. The recursion for dΦ is linear in its states
 (dE, dc, dZ, dP) and the fields are inputs, so each term of a result follows one chain of operations, and n counts the
@@ -679,7 +679,7 @@
 with the trusted code of section 11). Over all 49 intervals r_min is at most 3.29×10⁻¹² and r_max at least 1.31×10⁻¹²,
 on different intervals.
 
-**Where it stops.** Z at the near column (67, 1) is at most 0.96671, on [81/20000, 41/10000]. On the last interval it is
+**Where it stops** (superseded: section 16 passes this limit, by Lemma 10). Z at the near column (67, 1) is at most 0.96671, on [81/20000, 41/10000]. On the last interval it is
 0.9663, where (1 − Z)² = 1.1×10⁻³ against 2Z₂Y₀ = 6.7×10⁻⁴. Their ratio falls from 3.0 to 1.7 over the last five
 intervals, and a fit puts it at 1 near e = 0.00426, so little is left on this setting. Two limits lie ahead, and
 Lemma 1 on the complex disc is the first. Its contraction constant grows with J and with e_r, the largest e the disc
@@ -815,7 +815,7 @@
 | 8.5×10⁻⁵ | 7.9×10⁻² | 2.2×10⁻⁶ | 7.9×10⁻⁸ |
 | 1.7×10⁻⁴ | 1.2 | 1.4×10⁻⁴ | 7.9×10⁻⁸ |
 
-(`patest.py` and its log in the raw folder). So the new intervals take `--pa=7`, which only adds terms to A_B; Lemma 3
+(`patest.py` and its log in the raw folder). So the new intervals take `--pa=7`: A_B is the interpolant of the inverse at 8 nodes. Lemma 3
 holds for any matrix polynomial.
 
 **Run** from `solver/inner_conv`, with `Q` of section 15:
@@ -856,7 +856,7 @@
 and at the two ends between the three intervals. `cover` over all 52 intervals finds one unbroken range [0, 1/198].
 **So for every real e in [0, 1/198], that is every real D ≥ 200, the system of section 1 has a real solution within
 r_min of the center of each interval that holds e, the only one within r_max of it, and it is one family in e**
-(*certified*, with the trusted code of section 11 and Lemma 10; not reviewed). Over all 52 intervals r_min is at most
+(*certified*, with the trusted code of section 11 and Lemma 10; reviewed once). Over all 52 intervals r_min is at most
 3.29×10⁻¹² and r_max at least 1.31×10⁻¹².
 
 **What limits each part.** Z is from a column beside the block, at (J+1, 1), on all three intervals; the block columns
```

Also: the CSV (`data/nk_box_second_wide.csv`) has no KDEG, PA or group column; `cover` reads them from the records. The raw
folder's `scripts/lowdiag.py` has `nk.KDEG = 8` while the note says its log is degree 7 (the script was edited after the run).
The repeat records `rerun/box_r2b` and `rerun/box_r6` carry code hashes c3ad7950 and ad18eb8b, not the file of section 16.

## Proposed findings row (status word of AGENTS.md)

```
#361 P2, D 200 to 240.1: section 16 of A_all_box_second reviewed with own scripts. Claim stands for every real D >= 200 (certified, reviewed once): 52 records reassembled, Lemma 10 re-proved, grouped near() equals the original, Z2 and 266 stored Delta rows redone, 16 thousand columns at three ends below bounds. Five gaps, none moves a number.
```

## Proposed issue comment

Review of section 16 (D 200 to 240.1) is done, with scripts that share no code with the program. The claim stands for every
real D >= 200: the 52 intervals close, the ends touch from 0 to 1/198, and the 51 joins hold from my own evaluation of the centers.

- Lemma 10 is true. Re e >= 0 gives |1 + (2p+1)e| >= max(1, |1 - e|), so both multipliers are at most 1 at every power. Its only use is `Wide.consts` on the disc; the real interval always had d = 1.
- Grouped `near()`: bit identical to the original in tail, interp and node, within 0.3 % of the rounding allowance in block and rounding; all-at-once identical.
- Z₂ again from the centre: within 1.0×10⁻⁶. Stored Δ: 266 rows with D >= 200 inside, 52 above e = 21/5000, D = 200 included.
- Own numbers at three random e and the six ends: (J + 1, 1) at 0.85 to 0.88 of its bound, ω within 2.2×10⁻¹⁶ of the first program's box. A scan of every near, far-power and far-harmonic column at the upper end of each interval (5.3 to 5.8 thousand each) stays below Z_near, Z_far_j and Z_far_mu.
- No wrong bound. Five gaps and seven wordings in the note, none moves a number: Markov's inequality applied to the Lebesgue function, a base hash that is the CRLF form of the committed file, a cache key without KDEG and PA, controls run at J = 60 and PA = 3, and the Accelerate sentence.

Branch `wip/i361-d200-review`.
