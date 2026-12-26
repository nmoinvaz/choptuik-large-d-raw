# REPORT: last review of solution 2's count of growing modes (#361, P13)

Start 2026-12-25 23:59 UTC (`start.txt`); written 2026-12-26 UTC. Worktree `~/wballrev3`, branch `wip/i361-ball-review3` from 7e7214203. No run lasted over 10 minutes
(the longest were `ball_final_review.py all`, about 8 minutes, and `circle_run`, 191 s), so no forecast file was needed.

## Verdict

No error in the mathematics of sections 9 (Lemma Crop), 10.4, 10.5, 12, 13, 14 and 15. One gap in what the headline sentence claims, three repairs.

| step | verdict |
|---|---|
| 1. §13 Lemma I, both directions | **holds as written for modes in 𝒫; gap G1** for the physical claim; repair R1 narrows it |
| 2. §12 H1 | **holds as written** |
| 3. §9 Lemma Crop, §10.4 H2x, §10.5 | **holds as written**; repair R3 |
| 4. §14.3 | **holds as written** |
| 5. `--circle`, table of 14.2 | **holds**; repair R2 and three notes on the code |
| 6. own count | five outside Re λ = −0.1, four outside 0.5; rates 0, 1, 2, 2.206976 ± 1.187382 i; seven planted wrong terms change it |

**G1 (the gap).** Lines 33–36 of `A_all_modes_cut.md` ("Five modes with Re λ > −0.1 follow by Lemma I, and **three growing modes besides the two
shifts** by §14.3") and the two bold rows of §15 (lines 1117, 1119) state a count of growing modes without "in 𝒫". Lemma I proves the identification for modes in
𝒫 = 𝒜₁ × 𝒜₁ (series with Σ|f|ρ^j < ∞). §13.1 itself says "analytic through the cone implies in 𝒜₁" is open (item 6 of A_all_spacetime_review.md §7). So a physical
growing mode outside 𝒫 is not excluded. R1 (Lemma R (iii) bootstraps from any weight, so 𝒫 may be enlarged to polynomially bounded scaled coefficients) covers
modes analytic in |u| < ρ; modes with a smaller radius stay open.

**Repairs.** R1: as above (review §1.3). R2 and R3: `finish` of `mode_cut_ball.py` writes no circle and no cache hash into the CSV row; add
`row.update(circle=CIRCLE, cache_sha256=str(prof["sha"]))`. Run 2 (`circle.txt`) names no cache; the evidence that it used a sound-tail profile of the same kind is
indirect (ε_th equal, `eta.npz` reused, flat cache refused). Also add the sentence on a₁₂ ≤ a₁₁ to 12.4.

## Branch

`git log 7e7214203..HEAD` (patches in `~/outballrev3/patches/`):

| commit | what |
|---|---|
| 863751b0f | ball_final_review: own count of the monodromy's multipliers |
| 869a85e03 | ball_final_review: exact modes against the propagated eigenvectors |
| c9570395a | ball_final_review: blocks, plant at both circles, table |
| 018e029a5 | ball_final_review: theta_hh of Lemma H2x from my own sums |
| c196f169d | proof: add the third review of solution 2's growing-mode count (review, CSV, SOFTWARE.md folder line from `make_doc_index.py write`) |
| e51ab8084 | ball_final_review: say the CSV digits vary with BLAS threads |

## Commands (from the root or `solver/inner_conv`, `OMP_NUM_THREADS=1` or 2, under `nice -n 10`; exit code, decisive line)

| command | exit | decisive line |
|---|---|---|
| `ball_final_review.py centre CENTRE` / `--mutate=centre_omega` | 0 / 1 | residual 1.42e-15 over j < 95; PASS / FAIL centre |
| `count --J=56 --K=256` | 0 | five outside −0.1, four outside 0.5; λ 2.206976 ± 1.187382 i, 2.000000, 1.000000, 0.000001 |
| `count --J=40 --K=128 --mutate=nowi / nogi / noch / halfi / rho / omega / magnus2` | 1 each | counts 3/1, 4/4, 2/2, 5/4 (rates off), 5/3, 5/4, 5/4 |
| `modes` / `modes --mutate=sign` | 0 / 1 | eigenvalues −1.0000009, −2.1127944, −4.4638998; relative differences 9.3e-7, 4.4e-8, 1.3e-5 |
| `plant --circle=0.5` / `--mutate=noresolvent` / `--circle=-0.1` | 0 / 1 / 0 | sd 4, K₀ 50, \|R\| 6.508e10; bound 1.19 against truth 0.999 at 1.0× |
| `h2x` / `h2x --mutate=nogain` | 0 / 1 | θ_hh 0.8822 (x = 1.25, J = 110), 0.4981 at weight 1 |
| `blocks` / `blocks --mutate=big` | 0 / 1 | \|M_th\| 1.2e-11; one entry (k_80, h_81) from the tail into the head |
| `beta` / `beta --mutate=exponent` | 0 / 1 | recursion and closed form agree to 1e-40 for n < 120 |
| `converge` | 0 | J = 40, 56, 72, 110 and K = 256, 512: five outside, rates within 2e-5 |
| `table CENTRE --csv=...` | 0 | 72 rows, `solver/inner_conv/data/ball_final_review.csv` |
| `all CENTRE` (22 commands) | 22 of 22 as wanted | `~/outballrev3/all3.log` |
| `mode_cut.py h2x CENTRE --abs=1.37e-20 --Js=110 --xs=1.25 --q=0.8` / `--mutate=nogain` | 0 / 1 | s 2.172e-6, J\* 146.5 |
| `ball_ident_check.py` dyson (+4 mutations), jordan (+2), moments (+3), weights (+1), exactmodes (+1), crop (+1), flatdom (+1), circle_pilot (+1), circle_run (+1) | 0 plain, 1 each mutation, 24 of 24 | `~/outballrev3/ident.log` |
| `ball_ident_check.py circle_run CENTRE flat.npz --J=80 --N=101 --K=400` | 0 | r₂: \|R\| 6.505e10, a₁ 7.836e-4, left 8.399e-4 (`circle_run.log`) |
| `wrap_prose.py --since 7e7214203` | 0 | 0 of 263 files gained prose lines over 120 |
| `proof_status_lint.py` | 0 | 0 lines listed |
| `check_links.py` | 0 | 2300 links, 0 broken |
| `make_doc_index.py write`, then `check` | 0 | check: pass |
| `solver/proof/check_la_sites.py` | 0 | 3081 sites, 0 left |
| `check_csv_makers.py` | 0 | 503 tracked CSVs, the new one named by `ball_final_review.py` |

The comparison of every number of the table in 14.2 with `go2.log` and `circle.txt` is in review §5: all entries equal.

## Not done

* The two ball runs were not rerun. The float64 profile μ, d, Δ of `mode_tail.py` and the allowances (trusted code of §15) were not re-derived.
* My count is float64 evidence (rates to 1e-6, Magnus K = 256), not a bound. `plant` tests `BallResolvent` on my J = 56 monodromy, not on the J = 80 steps (not on this machine).
* R1 is argued, not run through a program. Item 6 (smooth modes are analytic) is untouched. The claim that radius < ρ cannot occur is not proved.
* Not checked: the content of `data/mode_cut_ball2.csv` for the two ball rows (they are in the raw-data repository, which is not cloned here).

## Wrong or unclear in the notes (none edited)

1. G1 above.
2. `A_all_modes_cut.md` line 7 and lines 17–23 still say "Conditional" / "float64 numerical evidence" ahead of the paragraph that says *certified*.
3. Lines 295–297: "…were run again: the line of `controls` in the table above (…)" is a broken sentence.
4. `mode_cut_ball.py`: `cmd_resolv` compares with `mc.Resolvent` at −0.1 whatever `--circle` is (a false alarm at 0.5); `cells_path` compares the circle as a string; the CSV row has no circle.
5. `SOFTWARE.md`'s folder line for `solver/inner_conv/` now shows my script's first line because the generator takes the first file alphabetically (`make_doc_index.py write` changed it; committed).

## Proposed findings row (*conditional* on item 6)

`#361 P13 third review of solution 2's mode count: no error found; five multipliers outside Re λ = −0.1 and four outside 0.5 reproduced by independent float64 code (rates 0, 1, 2, 2.206976 ± 1.187382 i); Lemma I holds for modes in 𝒫 = 𝒜₁×𝒜₁, physical modes outside 𝒫 not excluded (item 6) — status: certified count, conditional identification; repairs R1–R3 listed in A_all_modes_cut_review3.md`

## Proposed issue comment

Third review of solution 2's growing-mode count (`proof/A_all_modes_cut_review3.md`, branch wip/i361-ball-review3). Result: no error in sections 9, 10.4, 10.5, 12–15.

| step | result |
|---|---|
| Lemma I (§13), both directions, Jordan chains, parity, signs of the exact modes | holds for modes in 𝒫; gap: "in 𝒫" is dropped in the headline sentence and §15 |
| H1 (§12): Dyson constants, moments for the true solution, compactness, Riesz projection | holds |
| Lemma Crop, H2x (θ_hh 0.8822 reproduced from independent sums), envelope | holds |
| §14.3: five and four give three | holds |
| `--circle`: every number of 14.2 equals the logs; `plant` at the second circle, `ball_ident_check.py` and mutations | pass |
| independent float64 count (own linearization): five outside −0.1, four outside 0.5, rates 0, 1, 2, 2.206976 ± 1.187382 i | agrees; 7 planted wrong terms change it |

Open: modes of the physical problem that are analytic along the segment but whose series has radius below ρ (item 6 of A_all_spacetime_review.md §7).
Repairs: write "in 𝒫" at lines 33–36 and in §15; write the circle and the cache hash into the CSV row of `mode_cut_ball.py`.
