# REPORT: independent review of the closing lemmas of solution 2's mode count (#361, P13)

Branch `wip/i361-ball-review2` (from a9a93d9aa), written 2026-12-25 22:10 UTC for t5. Started 21:09 UTC (`start.txt`), about 1 h of the 7 h used.
Patches: `~/outballrev2/patches/`. Forecast and its score: `forecast.md`. Logs: `controls.log`, `work/`, `flat/`. My derivations: `own.md`. No command was declined by the permission check.
The note of record is `proof/A_all_modes_cut_review2.md` (a verdict table by lemma first).

## Verdict

Every new lemma is **true as stated and its proof is complete**: Lemma D, Lemma H2x, Lemma Ω, Lemma E and H1. The program uses each in the units and on the range where it
was proved, with the exceptions below. What I found:

* **Lemma H2x is not needed (finding 1).** The weight e^(0.2 (a + 1)) in `tail_terms`' `ga` (`mode_tail.py:146`), the author's open item "on the sequence index, not on the layer", is
  conservative: the tail–tail block has flat layer weights (φ(j) = min(j, J + 1), J_c ≤ J_M), so no weight belongs on it; `ga` also weights G and not Y, and the sums `wa`, `Cu` over the same
  columns carry none. The weight is the only place where a product of two unknown differences carries a weight on both factors, and the only reason for H2x. With the weight dropped and the certificate's
  r_t flat at every power, the float64 pipeline at J = 80, N = 101, K = 400 gives the author's row `h2plain_env147` **in every printed digit** (left side 2.463035e-3, 5 outside, tail sound). The
  *conditional* on `h2x` goes.
* **H2x is confirmed in balls anyway.** My own ball fields (all harmonics to 270 with an ℓ¹ remainder, powers to 300, majorant beyond) give θ_hh = 0.88212 (x = 1.25, J = 110), θ_low = 160.84, the plain θ_hh = 0.49807 and a
  self-map at s = 9.23e-7 (the note: 0.8822, 161, 0.4981, 2.17e-6). The note's table agrees to 3 or 4 digits for all 12 rows; its s is the larger everywhere (J* 146.5 against my 142.7), as an upper bound must be.
* **Lemma D** (item 2, place by place): the true solution enters only through the plain r_t at the head's entries, the coupling, ε_th and the count; the one place with weights on a difference is `ga` (above).
  Planted truth (`dplant`): the bound holds in every case and reaches 0.856 of the true change (all of the budget on Y_(0,1)), and 1.000 for ω alone (the explicit 1/ω is attained).
* **Lemma Ω**: the derivative, the units (slack and Ω both per ω_lo, cell sums in a₁₁) and the constant are right. At J = 20 the program's a_Ω is 2.4×10⁵ above the true sup of |R (M′ − M)| (J = 30: 3.5×10⁷). The convexity remark is
  correct and not needed.
* **Lemma E**: no gap; every author value (window and extension) is at or above my ball ℓ¹ sums to power 300: the extension by a factor 2.3 to 4.4, the window by the 1e-10 allowance and more.
* **The ball fields are cropped at |μ| = 215 with no remainder** (`mode_cut_ball.py:67-78`); `TRUNC` = 1000 (`mode_cut.py:310`) covers it and is no lemma. My fields at M = 215 with the dropped parts carried give remainders
  ≤ 1e-34 against an allowance 3.05e-25 (finding 2): true by 3e7. The note's "enclosed in balls: the fields of the centre" should say so.
* **H1** (item 6): sources read, hypotheses checked; theorem numbers stay *(unverified)* for Kato; Pazy 5.6.1 is quoted by a paper that cites it, Acquistapace–Terreni (AT1, AT2, Example 2.1, Theorem 2.2) read in Pronk–Veraar. The note's γ is a sum to power 800
  of the centre and a flat slack (infinite beyond), so it is not a bound for the true solution; γ < ∞ holds by a moment argument. A shorter proof that avoids the Hölder hypothesis (a Dyson series in the semigroup of D, M compact) is in §6 of the note.
* **The missing link** (item 8): no lemma of A_all_modes.md says it; A_all_modes_second.md §7 item 5 lists it as "quoted, not proved". **Lemma I** (§7 of the note, sketch): the Jordan chains of L at λ and of M at −e^(λπ/ω) correspond, multiplicities equal.
* **A new gap (finding 10):** the count of five outside r = 0.928 (Re λ > −0.1) does not by itself locate the two multipliers that are not the exact modes λ = 0, 1, 2. "Three growing modes" (Re λ > 0) needs one more application of (★★)
  at a radius in (1, 2.113), expected count four.

**Status.** If t5's run closes (left side < 1, five outside) and the conditions of §8 of the note are done, the count of five **multipliers** outside |z| = e^(−0.1π/ω) may carry ***certified***, with the trusted code named:
`mode_tail.py`'s float64 sums of nonnegative terms (series, entries, Gershgorin d, Δ, allowances, factors 1 + 10⁻⁹ or 10⁻¹²), numpy `eigvalsh` and SVD norms in the Schur step with their 10⁻⁹ margins, `TRUNC`, FLINT/python-flint, the input r_t = 1.37×10⁻²⁰ of
`nk_point.py` (not re-run: its log is not in the raw clone here), and the named textbook theorems (or the Dyson argument). For "five growing modes of the physical problem" it stays ***conditional*** on Lemma I written into the note and on the second radius.
Until then I would not use *certified* for the sentence about growing modes.

## Commits (a9a93d9aa..HEAD)

    2c4364054 review_ball_close: ball fields, h2x constants, tailw, flatrun
    5c66caba6 review_ball_close: omega and lemmaE checks
    4ef1f851d review_ball_close: dplant, h2x table in balls
    cdf09ee56 review_ball_close: trunc check, keepweight controls, flatrun verdict
    2a5e9a117 proof: review the closing lemmas of solution 2's mode count

(`SOFTWARE.md` and `notes/README.md` were rewritten by `make_doc_index.py write`; the CSV is `solver/inner_conv/data/review_ball_close_h2x.csv`.)

## Commands (from `solver/inner_conv`; CENTRE = `~/in361b/centre_36_m131.json`; each plain command exits 0, each mutation 1; the log is `controls.log`)

| command | exit | decisive line |
|---|---|---|
| `fields CENTRE --JE=300 --M=270 --prec=128` (949 s) | 0 | c_300 1.49e-51, G_300 5.7e-47, remainders at 300: c 1.15e-54, G 7.46e-50 |
| `fields CENTRE --JE=135 --M=215 --prec=128` (185 s) | 0 | remainders at 135: c 9.1e-39, G 1.6e-34 |
| `h2x CENTRE F300 --abs=1.37e-20 --x=1.25 --J=110` | 0 | θ_hh 0.88212, self-map at s = 9.231e-7 holds, J* 142.69; PASS h2x |
| same `--mutate=nogain` / `--mutate=smalls` | 1 / 1 | FAIL h2x (mutation …) |
| same `--x=1.3` (unusable weight, a natural control) | 1 | θ_hh 1.1835 ≥ 1: no ball |
| `h2x` for x = 1.23, 1.25 and J = 100 … 150 with `--csv=data/review_ball_close_h2x.csv` | 0 each | 12 rows, all self-maps hold |
| `tailw CENTRE` | 0 | flat r_t: d with weight 3.0197e+50, without −16.2269; envelope: −16.1178 / −16.2269; PASS tailw |
| `tailw CENTRE --mutate=keepweight` | 1 | FAIL tailw |
| `flatrun CENTRE OUTDIR` (J 80, N 101, K 400, flat r_t, weight dropped) | 0 | outside 5, a_dat 1.1e-3, a_Ω 4.1e-6, ε_th 9.33e-4, left side 2.46e-3 (2.463035e-3 in `flat.csv`) |
| `flatrun … --mutate=keepweight` | 1 | tail not sound; FAIL flatrun |
| `lemmaE CENTRE F300` | 0 | extension mine/theirs ≤ 0.228 (c), 0.440 (W), 0.234 (Z), 0.317 (G); window ≤ 1 − 1.2e-10 |
| same `--mutate=halveext` (extension × 0.1) | 1 | G worst 3.171 at power 129 |
| `trunc CENTRE F215` | 0 | allowance 3.050e-25 against 100 × 9.91e-35 = 9.91e-33; PASS trunc |
| same `--mutate=big` | 1 | FAIL trunc |
| `omega CENTRE CACHE --J=20 --N=41 --K=200` | 0 | bound 2.6731e-08 vs true 1.1111e-13 (ratio 2.4e5) |
| same `--J=30` | 0 | bound 3.3040e-03 vs true 9.4314e-11 |
| same J = 20 `--mutate=tiny` | 1 | bound 2.6731e-14 vs true 1.1111e-13 |
| `dplant CENTRE --domega=0 --j0s=0,8 --random=0` | 0 | largest true/bound 0.856 |
| same `--mutate=shrink` | 1 | 85.618 |
| `dplant CENTRE --j0s=0 --random=0 --domega=1e-6 --offdiag=1` | 0 | 1.000 |
| same `--mutate=noomega` | 1 | ratio > 1e100 (entries with a zero bound) |
| `wrap_prose.py --since a9a93d9aa` | 0 | 0 of 262 files gained prose lines over 120 |
| `proof_status_lint.py` | 0 | 0 lines listed, 53 results |
| `check_links.py` | 0 | 2296 links, 0 broken |
| `make_doc_index.py check` (after `write`) | 0 | pass |
| `check_csv_makers.py` | 0 | 502 tracked CSVs, 434 named by a script |
| `solver/proof/check_la_sites.py` | 0 | 0 left, 0 stale |

Also: `mode_cut.py h2x` of the author (50 s, `h2x_author.log`): θ_hh 0.8822, s 2.172e-06, J* 146.5, PASS: the note's table reproduces.
Web: Acquistapace–Terreni conditions from arXiv:1312.0889 §2.1, Pazy Thm 6.1 hypotheses via arXiv:2508.09506 Prop. 1, Kato IV-1.1 via arXiv:2501.18556, IX-1.24 via arXiv:1206.0600 (secondary sources; Tanabe 1960 is a scan without text).

## Not done

* t5's ball run and the full ball profile; Lemmas 1 to 6, T, Q, L, Lemma 4 (the first review did most).
* The σ > 0 sums of Lemma E in balls beyond the window (my sums are at σ = 0 and all harmonics; the author's `majcheck` has σ = 0.6).
* A rerun of the certificate that gives r_t = 1.37e-20 and of the join of the two certificates: the log `point_160.log` is not in `~/raw`.
* The primary texts of Pazy, Tanabe and Kato (not available as text); V-3.2 not found at all.
* Lemma I is a sketch (completeness of the eigenvectors in the physical space is not addressed); my Dyson argument for H1 is not reviewed by anyone.
* The check of finding 10 itself (the second radius run).

## Anything wrong in the notes (details in the review note, §9)

1. A_all_modes_cut.md:416 and §10.4/§10.5: "the plain bound r_t at every power gives e^(0.2·800) r_t = 10⁵⁰ (the profile fails)" is true of `ga`'s weight, which is not needed; H2x is therefore an optional remark.
2. A_all_modes_cut.md:323: "enclosed in balls: the fields of the centre": the ball fields are cropped at |μ| = 215 with no remainder; `TRUNC` = 1000 (`mode_cut.py:310`) is unproved (true by 3e7 by my balls).
3. A_all_modes_cut.md §12: γ = 169.5 is a sum to power 800 with flat slack, not a bound for the true solution; theorem numbers *(unverified)*.
4. A_all_modes_cut.md:633 and A_all_modes_second.md:174: the identification is stated in neither with a proof (Lemma I).
5. A_all_modes_cut.md:7 "three growing modes": the count outside r does not locate the two non-exact multipliers (finding 10).
6. A_all_modes_cut.md:492 "e^(−18) of the first": 15.1 from the envelope's start, 18.5 from power 0.
7. `mode_cut.py` `core`: `aT`, `aO` use `cell[Ns[0]]` (right only for increasing Ns); `schur_bound` does not lower λ₀ by the Ω allowance (relative 1e-14); b is at ω̄. All immaterial.

## Proposed findings row (status word: *proved*; 365 characters)

`#361 P13 review 2: *proved* that the weight on G's index in mode_tail ga is not needed (tail-tail weights are flat), so Lemma H2x is not needed: flat r_t gives left side 2.463035e-3, 5 outside, same digits as the author's. H2x constants confirmed in own balls. Gaps: multipliers vs modes (Lemma I, sketch), where the 2 non-exact multipliers lie, H1 theorem numbers.`

## Proposed issue comment (#361)

Second review of the closing lemmas of solution 2's count (proof/A_all_modes_cut_review2.md, branch wip/i361-ball-review2).

Lemma D, Lemma Ω, Lemma E, Lemma H2x and H1 are true as stated and their proofs are complete. The weight on the sequence index in `tail_terms` (`ga`) is not needed, because the tail–tail block has flat layer weights; with it dropped the flat certificate radius gives the same left side to every digit, so Lemma H2x is not needed. H2x's constants are confirmed independently in balls (θ_hh 0.8821, plain 0.4981, s 9.2e-7 against the note's 2.2e-6).

| item | state |
|---|---|
| Lemmas D, Ω, E, H2x | fine; planted truth reaches 0.86 of the entry bound |
| ball fields cropped at 215, `TRUNC` = 1000 | unproved in the note; true by 3e7 (my remainders 1e-34) |
| H1 | theorem numbers unverified; a Dyson-series proof avoids the Hölder hypothesis |
| multipliers = modes, with multiplicity | not proved in the notes; Lemma I (sketch) |
| the two multipliers that are not λ = 0, 1, 2 | not located by the count; needs a second radius in (1, 2.113), count 4 |

Status: the count of five multipliers outside |z| = 0.928 may be called certified after t5's run closes, with the trusted code named in §8 of the review. "Five growing modes" stays conditional on Lemma I and the second radius.
