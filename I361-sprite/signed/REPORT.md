# REPORT (#361, "an end-term bound that keeps the signs") — t5's sprite, branch `wip/i361-signed`

Started 2026-12-22 20:36 (`start.txt`), finished 2026-12-22 21:20 by `date -u`.

## Verdict

1. **The cancellation is the de-mixing, and it is a discrete derivative.** Σ_j dem_j telescopes to Σ_k E_k x_{m,0}, which cancels the
   corresponding term of the formula for x_{ν,0} exactly (3.8, 9.8, 19.5, 35.1, 60.4, 100 times |x_{ν,0}| at ν = 3 to 13). What is left,
   near + rest = −b_j/T_{j+1}, has **no cancellation**: Σ|near| + Σ|rest| = 1.053, 1.007, 1.003, 1.001, 1.001, 1.001 of |x_{ν,0}|. The
   table of order ν solves x_{l+1} = a^ν_l x_l − b_l with no E in b (Lemma P, proved, checked to 10⁻⁴⁰).
2. **A bound that keeps it** (Lemma M, proved by the triangle inequality, conditional on the late level H1): the all-absolute-value majorant
   of that plain recursion. Run from x₁ alone in arb (200 bits): X_ν(0)/|x_{ν,0}| = 1.08 (ν = 3) to 1.80 (ν = 17), above the table at every
   step ν = 3..17, and X_ν(0)/X_{ν−2}(0) ≤ 0.009227 for ν = 21..99, against r_max² = 0.0373 and the truth 0.00856: 0.0961 per unit of ν against
   0.1932. This is certified for the majorant system. As a bound on f_ν for every ν it is **numerical evidence**: I have no ν-uniform closure,
   and H1 (the late level) is tested on the tables (true late peak ≤ 0.12 of the level) but not proved for ν > 17.
3. **The route that keeps the signs of the tails fails, by hand.** Lemma S writes N2+N3+M2+M3 exactly as Σ[α ρθ + β ΔR_j + γ ΔR_{j−1}] with
   β = −G_{k′}T^{m′}_{j+1}/T^ν_{j+1}; the growth (ν−1) of M2 is gone. But its absolute-value closure B_ν ≤ s_ν + Σ|G_{k′}|B_{ν−k′} has its pole
   at Ḡ(ε*) = 2, and already P̄₂/r_max² = 1/(8ω r_max²) = 0.8764 > ln 2 = 0.6931, so the rate is at least 0.2172 > 0.1932 (full P̄: 0.2361).
4. **F's equation does not close as a convolution** (ν enters as ε d/dε through T^ν_l; E = exp(−P(F)) is nonlinear). The majorant series has a
   simple pole (reader g = +1.001 to +1.003) at x = 108.4 (from x₁) or 115.6 (from the tables), beyond the disc of radius 26.8.

## Branch `wip/i361-signed` (rebased onto origin/main 6d97e669; first made from 978b84b3; patches in `~/out361j/patches/`)

```
4eb8d014 route3_signed.py: end terms with signs kept, plain majorant (#361)
2481941e check_la_sites.py: exempt route3_signed.py (#361)
f03e51e2 notes: add P6_route3 10.14, the end terms with their signs kept (#361)
```

Files: `solver/proof/route3_signed.py` (new), `solver/proof/check_la_sites.py` (one EXEMPT entry, needed for the lint to exit 0 as for the sibling
route3 scripts), `notes/P6_route3.md` (10.14, 100 lines), `SOFTWARE.md` (the folder count 159 to 160, written by `make_doc_index.py write`).

## Commands, exit codes, decisive lines (from `solver/proof`, `nice -n 10`; full output `~/out361j/runall_final.log`; F = `~/out361j/F.json`, F17 = `F17.json`)

Dumps: `route3_open.py --dump F.json 13 800` exit 0 (624 s, the forecast was 11 min); `--dump F17.json 17 300` exit 0 (956 s, forecast 16 min).

| command | exit | decisive line |
|---|---|---|
| `route3_signed.py --structure F` | 0 | I1 to I3 and the telescoping sum, ν = 5..13: all defects ≤ 5.1×10⁻³⁹ (bar 10⁻³⁰) |
| `--structure F --mutate=flip_dem` | 1 | I2 defect 2.0 |
| `--sums F` | 0 | ν = 13: Σ E x / x = 100, Σ near = 0.800, Σ rest = 0.200, identity defect 1.2×10⁻⁴⁰ |
| `--sums F --mutate=flip_sum` | 1 | identity fails |
| `--lemmaS F` | 0 | Lemma S defect ≤ 4.9×10⁻⁴⁰ (ν = 5..13, j < 200); Y/(N2..M3) = 0.997..1.001 at j = 795 |
| `--lemmaS F` with `drop_gamma`, `flip_beta`, `drop_H` | 1, 1, 1 | defect order 1 |
| `--gbar F17` | 0 | P̄₂/r_max² = 0.87644 > ln 2; Ḡ(1/r_max) ≥ 2.4023 (arb); ε* ≤ 4.6037, rate ≥ 0.21721; full P̄ 0.2361 |
| `--gbar F17 --mutate=gbar_small` | 1 | gate fails |
| `--majorant F17 99` | 0 | one step above the table at ν = 3..17 (1.076, 1.053, 1.052); per step 0.00865 to ν = 99; reader x* = 115.645, g = +1.003 |
| `--majorant F17 99 --mutate=maj_dropk2` / `--mutate=lapse_small` | 1, 1 | BELOW rows / lapse majorant below the dump's |
| `--majorant F17 99 --L0=25` and `--L0=90` | 0, 0 | X_ν(0) the same to 5 digits |
| `--majorant F 99` | 0 | from K = 13: per step 0.00867, x* = 115.323 |
| `--self F17 99` / `--self F17 99 --mutate=maj_dropk2` | 0 / 1 | from x₁: ratio to table 1.08..1.80, per step 0.00923, x* = 108.393, g = +1.001 |
| `--self_arb 99` / `--mutate=arb_gate` | 0 / 1 | arb: largest per-step upper bound 0.009227 (ν = 21..99); relative radius ≤ 1.2×10⁻⁵⁷ |
| `--h1 F17` / `--mutate=h1_small` | 0 / 1 | true late peak / level 0.12 (ν = 3) to 1.4×10⁻⁷ (ν = 17) |
| `--shares F17` / `--mutate=shares_off` | 0 / 1 | middle channels 0.795, 0.877, 0.929, 0.965 at ν = 19, 31, 51, 99 |
| `--parts F` / `--mutate=parts_off` | 0 / 1 | ν = 13, j = 795: Y/ΔR = 5.71, rest/ΔR = 5.19; identity ≤ 10⁻³⁰ for j ≤ 200 |
| `--planted` / `--mutate=nobranch` | 0 / 1 | pole 116.790; branch at 60 read 60.006 (g = 0.512); second pole 90.000; nobranch reads the branch as a pole at 60.379 |
| `--planted_scale F17` / `--mutate=scale_off` | 0 / 1 | exact homogeneity X_ν → A^νX_ν: 4.4×10⁻¹⁶ |

Lints (from the root, last run on the committed tree): `wrap_prose.py --since origin/main` exit 0; `proof_status_lint.py` exit 0; `check_links.py`
exit 0 (1662 links); `make_doc_index.py check` exit 0 (after `write`, which changed the folder count in SOFTWARE.md); `solver/proof/check_la_sites.py` exit 0
(0 left; `--selftest` PASS). `check_numbers.py --selftest` ran to its end (33 of 33 input mutations rejected, no failure line; the exit code was not recorded: `~/out361j/check_numbers_selftest.log`).

Independent checks and what they share: the majorant (numpy, then arb) is a second implementation of the recursions of `route3_late.true_tables` and shares
their model (10.10.4) with the dump; it shares no code with the R, ΔR, E machinery (10.12), and it is checked against the dump of `amp_flint_par` (above the
table at every ν ≤ 17, and ĝ, Ŝ ≥ the dump's |g|, |s| for 60 coefficients). It does not test the model itself.

## What is not done

- A ν-uniform proof that the majorant system keeps ≤ 0.0373 per step beyond ν = 99 (the ratio is constant to 4 digits from ν = 21; the channels that carry it are
  the middle ones, so it is a nonlinear fixed point, not a linear coupling). This is the open step. It needs a super-solution of the system, which I did not find.
- H1 (the late level) for ν > 17: the slack before X_ν(0) moves by 1% is 10⁴ to 10²⁷ times the level; a crude late bound with L0 ~ 2ν would discharge it. Not done.
- The model of 10.10.4 only (first tuned order, no ψ term, real ω = 2π/1.64389375). A lower bound on |f_ν| (10.13.1 compares with the true r_t^ν). The sign of
  `rest` against Y (they cancel 5.7 : 1 at ν = 13 pointwise); not needed by the plain route.
- The 640-bit phys-fit tables are numerical evidence; the self-contained majorant does not use them.
- Raw output: the logs are in `~/out361j/` (`runall_final.log`, dumps `F.json` 3.5 MB, `F17.json` 1.7 MB), not in a raw-data folder: t5 should copy them into
  `I361-sprite/signed/` (the note names it).

## Wrong or superseded in the notes (reported, not fixed except by 10.14)

1. 10.12.6 ("estimates of this kind do not close the tuned constants") and 10.13 (verdict: the induction in absolute values does not close) hold for the R, ΔR, E
   formulation. For the plain recursion without E the same induction in absolute values closes numerically, at 1.001 of |x_{ν,0}| per step. 10.14 says so; I did not
   edit 10.12 or 10.13.
2. 10.13's "third failure" (peaks X_m fall 0.054 per step, above r_max² = 0.0373) does not block the plain route: the peaks enter only through H1, with a slack ≥ 10⁴.
3. 10.13.4 reads the loss as "the absolute value" of the end terms; the exact cancellation inside N2..M3 is M2 + M3 against N2 + N3 (a factor ν − 1 in M2 is
   (ν − 1) − (m′ − 1) = k′ after combining), and the larger one is Σ dem against Σ E x_{m,0}.
4. Mine: the forecast (`forecast.md`) predicted that summation by parts leaves a loss of 0.3 to 3 times Σ|dem|; it leaves 1.001. Scored in `forecast.md`.

## Proposed findings row (≤ 400 characters)

| F??? | 2026-12-22 | The tuned constants' cancellation is the de-mixing telescope: Σ dem cancels ΣE x_{m,0} (3.8 to 100 times f_ν) exactly, and the remaining near + rest sums have no loss (1.001 of f_ν). The plain absolute-value majorant from x₁ alone gives X_ν(0)/X_{ν−2}(0) ≤ 0.009227 for ν = 21..99 (arb), against 0.0373 allowed and 0.00856 true. The route keeping the tails' signs fails (P̄₂/r_max² = 0.876 > ln 2). | numerical evidence | route 3, tuned constants | #361 |

(count: 398 characters in the third cell; the status word is *numerical evidence* because the closure for ν > 99 and H1 are not proved.)

## Proposed issue comment (#361)

The cancellation of the end terms is the de-mixing, and it is an exact discrete derivative. Σ_j dem_j telescopes to Σ_k E_k x_{m,0}, which cancels the
corresponding term of x_{ν,0} exactly (3.8 to 100 times |x_{ν,0}| at ν = 3 to 13). The rest (near + rest = −b_j/T_{j+1}) has no cancellation: Σ|near| + Σ|rest|
is 1.001 of |x_{ν,0}| at ν = 11 and 13. The order-ν table solves x_{l+1} = a^ν_l x_l − b_l with no E in b (proved; checked to 10⁻⁴⁰). The all-absolute-value majorant of that
recursion, run from x₁ alone in arb, lies above the tables at ν = 3..17 and has X_ν(0)/X_{ν−2}(0) ≤ 0.009227 for ν = 21..99, against 0.0373 allowed (truth 0.00856); series pole at
x = 108.4 (from x₁), 115.6 (from the tables). That is numerical evidence for a rate of 0.0961 per unit of ν; I have no ν-uniform closure and H1 (late level) is tested only to ν = 17.
The route that keeps the tails' signs fails by hand: its majorant has the pole Ḡ(ε*) = 2, and P̄₂/r_max² = 0.876 > ln 2, so its rate is at least 0.2172 > 0.1932.
No convolution equation for F closes (ν enters as ε d/dε, and E = e^{−P(F)} is nonlinear). Script `solver/proof/route3_signed.py`, note 10.14, branch `wip/i361-signed`.
