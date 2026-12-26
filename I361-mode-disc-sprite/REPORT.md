# Report: a growing mode with a small radius of convergence has the full radius (#361, P13)

Started 2026-12-26 01:06 UTC, finished 02:00 UTC (cap 07:06). Branch `wip/i361-mode-disc` in `~/wmodedisc`, patches in
`~/outmodedisc/patches/`.

## Verdict

**t5's argument is right as it stands. No sentence of it fails.** At D = ∞, for every r > 0, a solution h ∈ 𝒜(r) of
h = K(λ)h with Re λ > −0.1 lies in 𝒜(ρ) (Theorem 1 of the note, *proved* by hand with explicit constants; both parities
of μ, Jordan chains (step 4) and the weights of step 5 included). Gap G1 closes for every mode analytic at u = 0, for
both solutions. Four wordings need repair (none changes a result):

1. Step 2 writes |λ| in the tail bound. The proof needs Re λ for the power (2j+1+Re λ ≥ 2J+3−0.1) and |Im λ| for the
   harmonic ((M+1)ω − |Im λ|, or Mω inside the strip |Im λ| ≤ ω).
2. J and M depend on r: J ≈ C(r)/2 and C(r) ≥ β‖c‖²/r, so "every r > 0" means a head that grows like 1/r.
3. Uniqueness in step 3 holds in 𝒜(r) only. The tail equation has other, divergent formal solutions; the proof uses
   that they lie in no 𝒜(r). That is also the remaining question.
4. Step 5 needs Peetre's inequality (1+|ν| ≤ (1+|μ|)(1+|μ−ν|)) and the fields' norm in the weight, not only "smooth in θ".

Poles: A_λ has one only at λ = −(2j+1) − iμω, B_λ only at λ = −(2j+2) − iμω, so only for Re λ ≤ −1. For Re λ > −1 none
enters, for odd μ, even μ and μ = 0.

**Uncounted at D = ∞:** modes C^∞ up to u = 0 with a divergent Taylor series. One harmonic of the free equation (Y = 0,
c = 1) has h_{j+1}/h_j = (2j+1+a)(2j+2+a)/(2(j+1)), a = λ+iμω, so |h_j| ~ 2^j (j−1)! j^{Re λ+1/2}/|Γ((1+a)/2)Γ(1+a/2)|:
radius 0, Gevrey order 1. Remaining question, one sentence: *for Re λ > −0.1, is every solution of the linearized
equations at D = ∞ that is C^∞ in u up to u = 0 with u-derivatives bounded in θ, and whose Taylor series solves
h = K(λ)h, the sum of a convergent series?* For the free equation the answer is no (lateral Borel sums); only the
coupling to Y and c in θ could make it yes. Not closed.

**Finite D** (Theorem 2, *proved*): every h ∈ 𝒜(r) with h = K(λ,e)h lies in 𝒜(ρ) when q(s) < 1 and e‖c‖_s² < s for
s = r and s = ρ (q is the contraction constant of the equation for E, with the 20/19 of B). The J → ∞ limit of the
column norm is exactly e‖c‖_r²/r; all other terms (d₀, β_g, 1/(2J)) carry a factor 1/J. The condition says the disc
contains the cone: u = ec² has a root in (0, r) for every θ. The principal symbol of the (Y, Z) block gives
det = u(2τ+ωk)² − 4ec²τ², null curves ωx′ = x ∓ c with u = ex², and a characteristic u = const exactly at u = ec²: t5's
reading is right (sympy, `symbol`, exit 0; the sign mutation exits 1).

| D | cone u_h (float64) | least r, J = ∞ (float64) | ratio | certified e m² | ρ/(e m²) |
|---|---|---|---|---|---|
| 200 | 5.217 to 5.263×10⁻³ | 5.495×10⁻³ | 1.044 | 1.1660×10⁻² | 3.43 |
| 1000 | 1.0086 to 1.0103×10⁻³ | 1.0174×10⁻³ | 1.007 | 2.353×10⁻³ | 17.0 |
| 100000 | 1.00009 to 1.00010×10⁻⁵ | 1.0004×10⁻⁵ | 1.0003 | 2.362×10⁻⁵ | 1695 |

With the certified numbers (‖c‖_r ≤ ‖c‖_ρ ≤ m) every r in (e m², ρ] satisfies Theorem 2 at every D ≥ 200. For Theorem M:
its count in 𝒜_ρ is the count of all modes analytic in |u| < e m². It does not cover a mode analytic at u = 0 and along
the real axis through the cone whose series has a smaller radius (item 6 of A_all_spacetime_review.md 7, narrowed to
that), the smooth non-analytic modes at D = ∞, non-spherical modes, or the value of N₁.

## Commits (c7e69e142..HEAD)

    5765116d2 mode_disc_check: add the checks of the disc argument
    949004d4e proof: add A_all_modes_disc on the full radius of a mode

Files: `proof/A_all_modes_disc.md` (170 lines), `solver/inner_conv/mode_disc_check.py`,
`solver/inner_conv/data/mode_disc_constants.csv`, `mode_disc_test.csv`, `mode_disc_finite.csv`, and `SOFTWARE.md` (one
count in its folder list, from `make_doc_index.py write`). Not touched: README.md, the papers, any other note.

Center files. First solution: `~/in361/inf130.json` (the file of `mode_cert.py`'s run, A_all_modes.md 5; the raw folder
I361-modes is not on this sprite). Second: `~/in361b/centre_36_m131.json`. Finite D: float64 states of `conv.py`
(17 harmonics, 46 powers, radius 0.05), made here from `conv.py zero first`; at D = 200 their Δ = 1.6950887524618 against the
certified 1.6950887524622.

## Commands, exit codes, decisive line

All from `solver/inner_conv`, under `nice -n 10`.

| command | exit | decisive line |
|---|---|---|
| `conv.py zero first 46 0.05 3,7,13,17 --out=inf17.npz` | 0 | M 17: \|R\| 8e-16, Δ 1.6438937451251 |
| `conv.py go inf17.npz 17:46:0.05:D --out=st`, D = 100000, 1000, 200 | 0 each | D 200: \|R\| 9e-16, Δ 1.6950887524618 |
| `mode_disc_check.py all inf130.json centre_36_m131.json ST --out=DIR` | 0 (`ALLEXIT 0`), 9 min | 9 runs exit 0, 7 mutations exit 1, CSVs equal the committed ones |
| `constants` solution 1 / 2 | 0 / 0 | J 111, M 59 (r = ρ and ρ/2), J 123, M 65 (ρ/8) / J 254, M 122 |
| `test` solution 1 / 2 | 0 / 0 | exact mode λ = 1: \|Kh−h\|/\|h\| 2.7e-14 / 4.0e-14; bracket column 214.7 ≤ 248.4 |
| `free` | 0 | recursion = closed form to 2e-60; asymptote within O(1/j) |
| `symbol` | 0 | det and both null families match; `--mutate=sign` exit 1 |
| `finite` (D = 200, 1000, 100000) | 0 | least r / cone: 1.044, 1.007, 1.0003 |
| `columns` D = 200, 1000 | 0 | largest 5.703 ≤ 6.107; 23.29 ≤ 24.77 |
| `test --mutate=bpower` | 1 | bracket column 52.4 > C = 24.7 at r = ρ; 212.8 > 0.4 at ρ/8 |
| `test --mutate=halfi`, `noW`, `smallJ` | 1 each | exact mode fails; fails; C a = 3.9 > 1 |
| `columns --mutate=noe`, `free --mutate=exponent`, `symbol --mutate=sign` | 1 each | bound 5.06 < 5.70; asymptote off; det check |
| `wrap_prose.py --since c7e69e142`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `check_la_sites.py` (solver/proof) | 0 each | "0 of 278 files gained prose lines"; "0 lines listed"; "0 broken"; "check: pass"; 575 CSVs; "0 left" |

Forecast and score: `~/outmodedisc/forecast.md` (time 10 to 15 minutes forecast, 9 taken; results as forecast).

## What each ± or error is

Constants of section 2 are float64 norms of the center's series (*numerical evidence*, no enclosure). The finite-D
numbers come from float64 states with 17 harmonics (error about 10⁻⁸ in c); "cone" is a numerical solution of
ωx′ = x − c(ex², θ), the periodic one found backward over 12 periods. e m² is *certified* (A_finite_D.md 6,
data/cone_range.csv). Theorems 1 and 2 are *proved* by hand and not reviewed.

## Not done

- No independent review of the note or the program. The program and the proof share the formula for C(r); the column
  test uses the operator K applied to unit columns (code that shares only the field arrays), and Lemma 3's test uses
  `mode_pilot.py`'s K, which is separate.
- C(r) is the crude norm of the bracket, so J and M are not the least possible. Lemma 4 (high harmonics at e > 0)
  gives no value for M.
- The test of step 3 is on a truncated system. With the designed head the mode's tail is 4×10⁻¹¹, under the FFT noise,
  so the iteration shows nothing there; the J = 12, M = 13 head, under the bound, does reach the mode. Uniqueness in
  𝒜(r) versus 𝒜(ρ) is a statement about infinite sums that a finite system cannot test.
- The remaining question, and item 6 of A_all_spacetime_review.md 7 (a mode analytic on the real axis through the cone
  with a nearer complex singularity), are open.
- The raw-data folder for the first solution's center was absent, so no copy was made into the raw repository; I wrote
  nothing there.

## Anything wrong in the notes

Nothing wrong found. Statements that are now out of date or loose:

- A_all_modes_cut_review3.md 1.3 ends "What stays open: modes whose series has radius below ρ". Theorem 1 closes it for
  modes analytic at u = 0 (with the weights of 1.3).
- A_finite_D.md 6 says "sup |c| ≤ m"; m is a norm bound at radius ρ (1.5256 at D = 200;
  sup c over u ≤ 0.04 in float64 is 1.20). True but loose: the note's e m² is 2.2 times the cone's far edge.
- A_all.md 6: "this norm cannot reach n below about 60" is the condition at r = ρ. Theorem 2 needs it only for the
  radius ρ it concludes in, so the least D of the conclusion still comes from e‖c‖_ρ² < ρ.

## Proposed sentence changes (not made)

**A_all_modes.md**, after the Claim in section 1: "The modes counted are those h with Σ|h_{j,μ}|ρ^j finite. This loses no
mode analytic at u = 0: by A_all_modes_disc.md, Theorem 1, a solution of h = K(λ)h with Re λ > −0.1 that has any positive
radius of convergence (in the weighted sense of its 1.3) has Σ|h|ρ^j finite."

**A_all_modes_cut.md**, lines 33 to 36 and the two bold rows of section 15: replace "Not claimed: modes whose series has a smaller radius,
completeness, and finite D (Theorem M)" by "By A_all_modes_disc.md, Theorem 1 (constants for this solution: C(ρ) = 509.2,
J = 254, M = 122), every mode analytic at u = 0 is in 𝒫. Not claimed: modes smooth but not analytic at u = 0
(A_all_modes_disc.md 3), completeness, and finite D (Theorem M)." Keep "in 𝒫" in the bold rows; add that it is a count of all
modes analytic at u = 0.

**A_all_spacetime_review.md**, section 7, row 6: "(a)(i) smooth modes are analytic | closes the definition of a mode" becomes "(a)(i)
modes analytic at the center have the full radius ρ (D = ∞: A_all_modes_disc.md, Theorem 1; finite D: Theorem 2, series radius
≥ e m²). Open: smooth but not analytic modes at D = ∞, and at finite D a mode analytic along the real axis through the cone
whose series at 0 has a smaller radius." In section 5, Theorem M: "exactly one growing physical mode among the spherical
perturbations in 𝒜_ρ" gains "(these include every spherical mode analytic in |u| < e m²)".

## Proposed findings row (*proved* for the theorems, *numerical evidence* for the numbers)

A mode analytic at u = 0 has the full radius ρ at D = ∞ (A_all_modes_disc.md, Theorem 1, proved), so gap G1 closes for modes analytic at the center. At finite D the condition is e‖c‖_r² < r: the disc holds the cone (least r / cone = 1.044, 1.007, 1.0003 at D = 200, 1000, 10⁵, numerical evidence). Smooth non-analytic modes at D = ∞ stay uncounted (free series ~ 2^j (j−1)!).

## Proposed issue comment

t5's argument for gap G1 (a growing mode with a small radius of convergence) holds. At D = ∞, for r > 0, a solution
h ∈ 𝒜(r) of h = K(λ)h with Re λ > −0.1 lies in 𝒜(ρ): the head is finite, the tail operator is a contraction in 𝒜(r) and in
𝒜(ρ) once J ≈ C(r)/2 and M ≈ C(r)/ω, and the tail solution in 𝒜(ρ) is the one in 𝒜(r). It holds for both parities of μ and
for Jordan chains, and with the weight (1+|μ|)^s. No pole of A_λ or B_λ enters for Re λ > −1.

| solution | r/ρ | C(r) | J | M |
|---|---|---|---|---|
| 1 | 1, 1/2, 1/8 | 224.4, 116.9, 248.4 | 111, 111, 123 | 59, 59, 65 |
| 2 | 1, 1/2, 1/8 | 509.2, 200.7, 374.8 | 254 | 122 |

At finite D the condition is e‖c‖_r² < r, with the equation for E contributing only terms that fall like 1/J: the disc
contains the cone (principal symbol: characteristic at u = ec²). In float64 the least r is 1.044, 1.007 and 1.0003 times
the far edge of the cone at D = 200, 1000 and 10⁵. With the certified e m² every r in (e m², ρ] serves for D ≥ 200.
Uncounted: modes smooth but not analytic at u = 0 (the free equation's series grows like 2^j (j−1)!), and at finite D a
mode analytic along the real axis whose series has a smaller radius than r. Note: proof/A_all_modes_disc.md, program
mode_disc_check.py, tables data/mode_disc_*.csv; not reviewed.
