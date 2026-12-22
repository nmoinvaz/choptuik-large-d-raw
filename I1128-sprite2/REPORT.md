# REPORT: #1128 question 1, a D-uniform bound for form S's slaving solve

Start 2026-12-22 02:16 UTC (`~/out1128/start.txt`), end 03:17 UTC (`date -u`). Branch `wip/i1128-slaving` in `~/w1128`.

## Verdict

The lemma is written and checked. For L = ω∂_θ − (n − 1) − q with μ = n − 1 + q:

- **L²:** 1/rms(μ) ≤ ‖L⁻¹‖₂ ≤ 1/(n − 1 + q_min). *Proved* (by hand, not reviewed). Exact for the collocation matrix.
- **Sup, continuous operator:** ‖L⁻¹‖_∞ = max B/(n − 1) ≤ 1/(n − 1 + q_min); L⁻¹ is order-reversing; B > 0 always and
  (n − 1)/(n − 1 + q_max) ≤ B ≤ (n − 1)/(n − 1 + q_min). *Proved* (not reviewed).
- **Strip |Im θ| ≤ σ, sup:** 1/(n − 1 + min Re q). **Weighted ℓ¹:** 1/(n − 1 + q̄ − ‖q − q̄‖_σ), exact on the grid.
  *Proved* (not reviewed).
- **First and second derivatives** of B in p, m, c (and m_h, ω) with explicit constants, and the c equation's slaved factor
  n − 1 drops out of its derivative. *Proved* (not reviewed); the identities are *checked symbolically*.
- **Hypothesis on q:** one inequality, q_min > −(n − 1). Inside the cone q ≥ −½(c² − x²)₊(p + m)²/x² (algebra) and, from
  p₁ + m₁ = 0 and the order-x terms, q = x²[2(n − 1)/(n + 1)(p₁ − p₁′/(n − 1))² − 2p₁′²/(n² − 1)] + O(x³) at the centre
  (*checked symbolically*). At the horizon q = 2m_h² ≥ 0, so 1/(n − 1) with no hypothesis.
- **On the nine states** (D 250 to 32000, 54 solves) every check passes. q_min ≥ −4.8×10⁻⁶ against n − 1 ≥ 247,
  (n − 1)q_max = 12.5 to 13.3 (q = O(1/n)), (n − 1)‖L⁻¹‖₂ in [1 − 1.0×10⁻⁴, 1] and (n − 1)²|B − 1| ≈ 12.5 to 13.3.
- **A finding that bears on how a certificate is built:** the collocation matrix's own ∞-norm is **not** 1/(n − 1): it is
  1.72/(n − 1) at D 250, 1.19 at D 2000 and 1.01 at D 32000, because the kernel's width ω/(n − 1) falls below the grid's
  spacing. A certificate must use L² or the weighted ℓ¹ norm for a matrix, where the bound is exact.
- **Not given:** the p, m, c blocks, the horizon series' growth, the centre's x^{1−n} mode, Δ's near-null directions, the
  θ-tail, and x between nodes (note §6). The numbers are float64, not enclosures.

## The branch's commits

```
f38e6a80 lit_gaps_dss: bound form S's slaving solve against the states         solver/lit_gaps_dss/slaving_bound.py
b42f3981 notes: add SLAVING_BOUND, a D-uniform bound for form S's slaving solve   notes/SLAVING_BOUND.md, notes/README.md, SOFTWARE.md
```

`notes/README.md` and `SOFTWARE.md` are the generated index (`make_doc_index.py write`: one row, one folder count 3 → 4).
Patches: `~/out1128/patches/0001-…patch`, `0002-…patch` (made from `origin/main..HEAD` after squashing my five working
commits into these two; the five were committed and patched at each step as asked).

## Commands run (exit code, decisive line)

All from `~/w1128`, `nice -n 10`, one process each, never more than three at once.

| command | exit | decisive line |
|---|---|---|
| `explore.py`, `explore2.py` (scratch, not in the repo: q's range per node; a first c-equation check) | 0 | q_min/(n−1) = −1.95×10⁻⁸ at D 250; c check residual 9.6×10⁻⁹ true against 7.8×10⁻⁴ swapped |
| first full run of an earlier `slaving_bound.py` (02:33 to 02:45) | **1** | 38 checks: strip σ 0.25 `max|u| = 4.68907e-06 > bound 4.68892e-06` (and similar), and one random f at D 32000 `1.00000013678 > 0.999999999999991` |
| `slaving_bound.py ~/states/release_ls_h*_D*.npz --rows=1` (final script, 03:02 to 03:13, `~/out1128/final_run.log`) | 0 (the launcher did not keep the code; the script prints `all checks pass` only on return 0) | `all checks pass (9 states)` |
| `slaving_bound.py ~/states/release_ls_h31_D250.0000.npz --fast=1 --einstein=1` (`einstein.log`) | 0 | `einstein n = 2: G^t_t, G^r_r, G_tr residuals: 0 0 0`, same for n = 3 |
| `… D250 D1000 --fast=1 --mutate=flux` (`mut_flux.log`) | 1 | `FAIL: 13 checks`: `derive`, `cnode` 0.0326 and 0.00815 of \|ln c\| against the bar 10⁻⁵, and the second-derivative formula against differences (partly an artifact of the mutant, see below) |
| `… --mutate=nm1` | 1 | `FAIL: 2 checks`: `cnode` residual 0.55 |
| `… --mutate=bound` | 1 | `FAIL: 12 checks`: `L2 norm 0.99998891 outside [0.99998881, 0.99998015]` |
| `… --mutate=planted` | 1 | `FAIL: 4 checks`: `planted constant: ||L^-1||_2 = 0.004042527388123055, exact 0.004042531430650442` |
| `wrap_prose.py --since origin/main` | 0 | `0 of 152 files gained prose lines over 120 since origin/main` |
| `proof_status_lint.py` | 0 | `0 lines listed, 52 results in the reference` |
| `check_links.py` | 0 | `1631 links checked, 0 broken` |
| `make_doc_index.py check` | 0 | `check: pass` |
| `solver/proof/check_la_sites.py` | 0 | `0 left, 0 stale exemptions, 0 false premises` |

About the first full run's 38 failures. They were not bound violations. The script took the supremum of |q| on the
strip line and the normalization of a random f at 129 and 4001 samples, so both were low by 10⁻⁵ to 10⁻⁷ relative. I
replaced the sampling with a grid and a bounded search about its best point (`sup_of`) and kept the 10⁻⁹ bars. A
second pass found the c check's residual was inflated by forming B − 1 as (1 + u) − 1 (10⁻⁷ at D 32000); it now uses u, and
the residual is 1.6×10⁻¹² there. I also dropped σ = 0.5 from the default list because the float64 weighted norm carries
noise of order e^{σM}ε, and the script now fails if that noise exceeds 10⁻⁶ of the bound. Those are the only changes
between the first run and the final one apart from the `--fast` flag and the sub-checks listed in the note.

The `flux` control's third catch (the second-derivative formula against central differences) fires because the mutant
swaps q only in the slaving solve and not in the closed-form derivatives. `derive` (symbolic) and `cnode` (the state's
own c values) are the independent catches. The `nm1` mutant passes every bound, since the bounds use the same n − 1
throughout; only `cnode` ties n − 1 to the data.

The forecast (`~/out1128/forecast.md`, scored at its end) was written before the first run but after I had printed q's range
at every D, which I disclosed in it. Two items missed: (n − 1)‖L⁻¹‖₂ at D 8000 (1 − 1.04×10⁻⁷ at the horizon against my
10⁻⁷), and q_min/(n − 1) at D 250 (1.9×10⁻⁸ against 10⁻⁸). Both of those q values I had already seen. The run-time item
missed too (under 11 minutes against 30 s) because the continuous solves came later, and the float64 noise at σ = 0.5 was
unforeseen.

## What is not done

- No interval arithmetic and nothing in `solver/proof/`: every number is float64. A certificate at one D redoes q_min,
  ‖q̃‖_σ and the three norms in enclosures.
- No independent review of the proofs (the note says "not reviewed"). The second implementation is partial: the symbolic
  `derive`, the Radau solve of the continuous operator (shares only q with the matrix) and the Green-formula quadrature of
  the planted cosine are independent of the collocation matrix, but I wrote all of them.
- The strip is tested at σ = 0.25 only, and the weighted ℓ¹ norm at σ ≤ 0.25. σ = 0.5 and beyond need extended precision
  for the *measured* column; the bound itself holds up to ‖q̃‖_σ < μ̄, which the table has at σ = 0.5 (0.096 at D 250).
- x between the nodes: five nodes and the horizon only. The centre expansion is symbolic, checked against the first node
  (q/(x² q₂) = 0.993 at D 250, 1.000 from D 4000).
- The lemma is not applied to a Newton–Kantorovich estimate: the p, m, c blocks, the horizon series' growth, Δ's near-null
  directions and the θ-tail are named in §6 and left.
- The D 68 to 264 form-A states of `mc_states.py` were not re-run (the task's states are form S).
- The log is in `~/out1128/final_run.log`; the note cites it as `slaving_bound_run.log`, which t5 should place in the raw-data
  folder for #1128 (`I1128-<machine>/`, with its README). I did not touch the raw-data clone.
- `check_numbers.py` was not run (no README or paper number changed, and none of the note's numbers has a check there).

## Anything wrong in the notes

- LIT_GAPS_DSS.md §2 says the slaving's "inverse has norm 1/(n − 1)". That holds in L² (to 10⁻⁴ at D 250) and for the
  continuous operator in sup norm, but not for the collocation matrix in ∞-norm: 1.72/(n − 1) at D 250. Not wrong as written
  (its measured column is the L² norm), but easy to misread. Lead 5's bound 1/(n − 1 − ‖q‖) is right and is weaker than the note's.
- The task text says "inside the light cone (x < c) q need not have a sign" and gives the regularity as p − m = O(x). The
  stronger fact is p + m = O(x²) (m₁ = −p₁, forced by the order-x⁰ terms), which gives q = O(x²) with a negative part of
  O(x²/n²). All five nodes, x = 0.3 to 0.707, are inside the cone.
- `hp/form_s.py`'s docstring and `mc_states.py` call FS_MUT_FLUX "swapped (x − c) and (x + c)"; correct. The Rust comment at
  `hp/src/form_s.rs:45` writes the mutant's q with the signs swapped, also correct. Nothing to fix.

## Proposed findings row (status word from AGENTS.md; 391 characters)

F811 | Form S slaving solve L(B−1) = q: ‖L⁻¹‖₂ ≤ 1/(n−1+q_min); sup norm of the continuous L⁻¹ = max B/(n−1), same bound; strip and weighted-ℓ¹ versions; explicit ∂B, ∂²B bounds in p, m, c. Needs only q_min > −(n−1) (states D 250–32000: q_min ≥ −4.8e-6). Proved by hand, not reviewed; numerical evidence on 54 solves. Collocation ∞-norm is 1.72/(n−1) at D 250. p, m, c, horizon, Δ blocks unbounded.

## Proposed issue comment

> #1128 question 1: a D-uniform bound for form S's slaving solve is in `notes/SLAVING_BOUND.md` (branch `wip/i1128-slaving`,
> two commits). With μ = n − 1 + q, **‖L⁻¹‖₂ ≤ 1/(n − 1 + q_min)** and ≥ 1/rms(μ); for the continuous operator
> ‖L⁻¹‖_∞ = max B/(n − 1) ≤ 1/(n − 1 + q_min), B > 0 always, and strip and weighted-ℓ¹ versions hold (the ℓ¹ one exactly
> on the grid). The only hypothesis is q_min > −(n − 1). Inside the cone q ≥ −½(c² − x²)₊(p + m)²/x², and the centre
> gives q = O(x²) with negative part ≤ 2x²p₁′²/(n² − 1). The horizon has q = 2m_h² ≥ 0. ∂B and ∂²B in p, m, c are bounded
> with explicit constants (∂B/∂p = O(n^{−3/2})), and the c equation's factor n − 1 drops out. Status: proved by hand, not
> reviewed. On the nine states (D 250 to 32000, 54 solves) every bound holds: q_min ≥ −4.8×10⁻⁶, (n − 1)q_max = 12.5 to
> 13.3, (n − 1)‖L⁻¹‖₂ in [1 − 10⁻⁴, 1]. Controls (`--mutate=flux|nm1|bound|planted`) exit 1. **One caution:** the
> collocation matrix's own ∞-norm is 1.72/(n − 1) at D 250 and 1.01 at D 32000, so a certificate must use L² or the
> weighted ℓ¹ norm for a matrix. Not given: the p, m, c blocks, the horizon series' growth, the centre's x^{1−n} mode,
> Δ's near-null directions, the θ-tail, and x between the nodes. The numbers are float64, not enclosures. The log of the
> run needs a folder in the raw-data repository.
