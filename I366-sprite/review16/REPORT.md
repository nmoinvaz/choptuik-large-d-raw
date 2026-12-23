# Review of B_chain.md section 16 (#366): report

Started 2026-12-22 21:43 UTC (`start.txt`). Written 2026-12-22 22:40 UTC (clock `date -u`). Branch `wip/i366-review`.

## Verdict

**No step breaks the claim. n₀ = e^{84.75} and C₇ = e^{62.82} at u\* = 0.00850084 are certified, conditional on Braaksma's
theorem and on one repair:** R (B5(1) at the outer radius) is proved at the wrong working radius. The stored run uses
Z′ = z₀ = 0.002 as the working radius. In `b5_bounds.py` Z is the working radius, and the boundary ray arg z = α of
𝒲⁺ is reached only to |z| = Z′ cos κ = 0.00191. The flow starts at |z| = 0.002, so it needs Z′ = z₀/cos κ = 0.0020935.
That run certifies too (`zprime.py`: ok, Λ = 0.412). Its start data are larger by up to 5.6 % (x_P), and my flow with
them is larger by 0.44 % (chain) and 0.18 % (exact flow). That moves ln C_E by about 0.004 and the degree test's
ln n from 84.689 to about 84.693. The 0.25 grid still gives 84.75.

What I reran reproduces the stored record: B8 and (H8) (bit-equal δ), B5(1) at Z = 0.0085, 0.0089, 0.0091 (Λ 0.96636,
0.99691, 1.01213), lemma LC and J at Z_B = 0.0089, lemma L, lemma P (χ equal), the flow (9579.66), B5(2), B7. My second
computation of the flow, with its own series, Jacobian, path and integrator, gives 8338.4 (the record's panel recursion)
and 5525.6 (exact flow) against the record's 9579.7. So the record is a bound above both, loose by 15 % and 73 %, of which
10.6 points are the record's quadrature envelope. The weak point is the controls of `b5_flow.py`, which pass three
mutated codes (finding 3).

## Branch commits

```
c7df3f43 notes: add B_chain_review16, a review of B_chain.md section 16 (#366)
c774cfbe b5_flow_check: use the shared exp and pow, add the dropP control
0ffa4bd0 b5_flow_check: a second computation of the exact-flow bound of b5_flow
```

The three below them (`56752a22` section 16, `9735bc81` and older, the code under review) are the author's. My worktree
was fast-forwarded to `56752a22` while I worked (reflog: "merge origin/wip/i366-flow: Fast-forward"). Section 16 was
not in my first checkout (`proof/B_chain.md` ended at §15); I read it with `git show 3150899f`, which has the same text.
Patches: `patches/0005` to `0007` are mine.
Besides the script and the note, the commit of the note holds the two index files `make_doc_index.py write` changed
(`notes/README.md`, `SOFTWARE.md`), since `make_doc_index.py check` fails without them.

## Findings (severity; file and line; what would fix it)

1. **gap.** `proof/B_chain.md:1083-1085` (§16.2 (5)) and `solver/proof/b5_flow.py:451`: B5′ is run at Z = z₀ = 0.002. See
   the verdict. Fix: `b5_bounds` at Z = 0.0020935, use its x′ (my flow: chain 8374.9, exact 5535.7); or start at z₀ cos κ.
2. **gap.** `proof/B_chain.md:1084`: "R holds because B5(1)'s proof uses Z_n only through the shape of 𝒲⁺" is not
   argued. I went through the proof (list in the note, finding 2): (a) Lemma 4 geometry, holds for any edge; (b) Lemma 5's
   a − (q+2) sin κ Z > 0 needs |z| ≤ Z, holds; (c) the suprema over Σ_Z need Z ≥ Z_n/cos κ (finding 1); (d) the Perron
   vector is certified by the run; (e) (H8)(i) needs 𝒲⁺ ⊂ 𝒟′_n, holds since |z| ≤ Z′ ≤ Z_B; (f) n enters through ε₀,
   τ₀ as upper bounds (cells use ε ∈ [0, ε₀], `b5_bounds.py:315`), so all n ≥ e^{L₀} are covered; (g) the inner-arc data
   do not depend on Z_n. Fix: state B5(1) with a fixed edge in B5_inner.md §4 with these lines.
3. **gap (controls).** `solver/proof/b5_flow.py` (checks, `checks()` at line 618): three mutated codes exit 0 with the
   recorded command and all comparisons on: C ← C block of the Jacobian dropped in series and cell matrix (9414.6, −1.7 %),
   P ← Φ coupling dropped (8261.3, −13.8 %), `--rcf=0.9` (tail ratio > 1, negative allowance, radB = 0; 9577.8).
   A gap of 0.1 % at the ray's end is rejected (exit 1). The bars (x ≥ |Z¹| at 1.17, forcing at 2.26) are wider than the
   error of a wrong block. Fix: a Jacobian check against central differences of the field (`b5_flow_check.py`), and
   refuse `--rcf` ≤ 1.
4. **nit.** `b5_flow.py:357-383` (`panel_flow`), the quadrature of ∫|X|Fb over sub-intervals with an interval envelope (`--node` 0.5 on
   the ray, `--nodearc` 0.01): with `--node=0.1 --nodearc=0.002` the sum is 8568.5, not 9579.7. ln C_E −0.11, ln n₀
   about 84.58 on a finer grid. Sound as it stands.
5. **nit.** `b8m_lcj.py:56`, `hj_probe.py:34`, `b5_label.py:377` fix u\* = 0.0081 (the last in `check`, which ignores
   `--ZL`). Lemma J uses its endpoint terms in the whole band F, so only the checks u\* ≤ Z_B and u\* n₀ > x_F² see it.
   With 0.00850084: lemma J θ = 0.18783 PROVED; the label check passes (numerical 0.0565 ≤ certified 0.3744).
6. **nit.** `proof/B_chain.md:1109`: the lemma LC record at Z_B = 0.0089 is not in the branch (only the Lipschitz matrix
   and lemma J's record), and is attributed to `hj_probe.py`, which calls `b8m_lc.py` and `b8m_lcj.py`. Rerun by me:
   closes 0.990, θ = 0.78699, d₀ = 3.586×10⁶.
7. **nit.** `proof/B_chain.md:1107`: B8 and (H8) ran with κ₁ = 0.6282493 (Z_B = 0.00889999947), LC and J with `--zb=0.0089`
   (κ₁ = 0.62824934). Harmless: the path needs |z| ≤ u\*/cos κ = 0.008898. Say so.
8. **nit.** `b5_flow.py:18-20` names `b5_bounds_k0.3_Z0.0085.json` as (B5) and `--b5` defaults to it; the defaults of
   `--rY` 0.5, `--L` 40, `--rcf` 2 differ from §16.7's 0.2, 80, 1.5. The B5′ record is not stored, only its flags and x′.

## Item 2, the outer radius: every place that uses it

Table in the note (finding 2). Only (c) fails as stored. Uniformity in n: ε₀ = e^{−84} and τ₀ = n^{−0.6} enter as bounds,
so every n ≥ e^{84} is covered; the chain's n₀ = e^{84.75} ≥ e^{84}.

## Item 4, the enclosure logic of `b5_flow.py`

- Path coverage: contiguity of every panel's start with the previous end is checked to 10⁻³⁰ (`b5_flow.py:507-510`);
  the last arc panel ends at θ = 0 exactly; the first starts at z₀. A gap of 0.1 % is caught (exit 1).
- Rounding: radii and densities are taken with `.upper()` and balls; the JSON inputs are inflated by 10⁻¹² against the
  double round-off of `float(.upper())`.
- Remainders: the series tail of B is bounded by Mc ratio^L/(1−ratio) with Mc the sup over the disc |σ| ≤ Rc and the
  polydisc rY around Y_N, which contains Y_in + tW; the second difference by M Σ rads/(rY (1−t)), the mean-value form with
  Cauchy on the shrunken polydisc, which is valid (not Schwarz's 2Mt). The interval Taylor model with an interval A₀
  encloses a time-varying perturbation, since interval matrix powers enclose ordered products. The scaled coordinate
  Φ/z is used consistently for the polydisc and the pad.
- K_f ⊇ X: half-width 1.2×10⁻⁹ against 10⁻⁹.
- Derivatives: B7 takes the value |Ẽ| ≤ C_E/n from the flow and the derivative from the majorant on 𝒦 (`b7_ift.py`,
  `CEd`), so no derivative is taken from the value bound.
- Mutations of mine that a correct code must reject: (1) junction gap 0.1 %: rejected; (2) C ← C block dropped: **not
  rejected**; (3) P ← Φ dropped: **not rejected**; (4) `--rcf=0.9`: **not rejected**. Exits in `mut/full/exits.txt` and
  `mut/final/exits.txt`.

## Item 5, the moved u\*

| lemma | range in u\* or Z | redone at 0.00850084 / Z_B = 0.0089? |
|---|---|---|
| B8, (H8) | Z_B (κ₁) | yes, rerun by me: closes, δ bit-equal to the record |
| B5(1) | Z, Λ | yes, Λ = 0.996914 (0.0089), margin 0.3 % |
| lemma LC | Z_B | yes, rerun by me: 0.990, θ = 0.78699 (finding 6) |
| lemma J | Z_B, x\* | yes, θ = 0.18783, also with u\* = 0.00850084 in its checks |
| lemma L | ZL = u\* | yes, ε_L = 0.37299; the check ran only at 0.0081 (finding 5), I ran it at 0.0085 |
| lemma P | ξ_L = √u\* | yes, χ equal to the record, 188 steps |
| (H8) for B5′ | none | same record |
| B5(2) | u\* | yes, C_E = e^{71.8642} |
| B7 | all | yes, n₀ = e^{84.75}, C₇ = e^{62.8157} |
| the flow | u\* | yes, 9579.66 |

## Item 6, the assembly (`asm/assemble.py`, `asm/asm.json`, own arb lines)

| quantity | mine | record |
|---|---|---|
| ln C_E | 71.86424 | 71.86424 |
| ln C_E with the majorant | 75.32322 | 75.32 (§16.1) |
| ln C₇ | 62.81567 | 62.81567 |
| ‖V‖‖V⁻¹‖ε_L | 0.68640 | < 1 |
| degree test, ln n | 84.68887 | grid 84.75 |
| Krawczyk passes from | ln n = 84.0 | |

The degree test of B7 dominates (Krawczyk passes 0.75 earlier). Of ln n₀ = 84.69: 1/(2u\*) = 58.82, ln(Σx_Φ) = 9.17,
ln u\*^{1−μ₊} = 3.49, ln‖V⁻¹‖ = 0.39, and 12.82 from Lemma P's ‖ℓ̃‖, ‖V‖, 1/(1−R) and min|J_D| on ∂X. The flow link,
ln Σx_Φ, is 9 of 84.7; its 0.11 of looseness is the nit of finding 4.

## Commands, exit codes and decisive lines (all from `solver/proof`; logs in `out366r/`)

| command | exit | decisive line |
|---|---|---|
| `b5_flow_check.py --out=chk/final/u0085.json` | 0 | chain 8338.39, fine 5525.56, halving 2.7e-9, `checks: PASS` (166 s) |
| `b5_flow_check.py --ustar=0.0081 --flow=b5_flow_u0.0081.json --jump=b5_jump_flow.json --b5=…Z0.0085.json` | 0 | chain 8075.90, fine 5331.75 |
| `b5_flow_check.py --mutate=fastsign\|noforce\|dropP\|hole` | 1, 1, 1, 1 | `MUTATION …: caught (exit 1)` |
| `b5_flow_check.py --x0=…` (Z′ = z₀/cos κ data) | 0 | chain 8374.94, fine 5535.69 |
| `b5_flow.py` (§16.7 command, `--nocompare` off) | 0 | 9579.66, `checks: PASS` (131 s) |
| `b5_flow.py … --node=0.1 --nodearc=0.002 --nocompare` | `checks: PASS`, exit not recorded | 8568.5 (468 s) |
| mutated copies of `b5_flow.py` (`mut/run.py`): jacCC, dropP, rcf0.9 | 0, 0, 0 | 9414.6, 8261.3, 9577.8 |
| mutated copy: junction | 1 | `panels are not contiguous at 24` |
| `b5_bounds.py --Z=0.0085\|0.0089\|0.0091 --kappa1=0.6282493` | 0, 0, 1 | Λ = 0.96636, 0.99691, 1.01213 |
| `b5_bounds` through `BB.run` at Z = 0.002 and 0.0020935 (`chk/zprime.py`) | ok both | max relative change of x′ 5.6 % |
| `b8m_scan.py 4 73.89 --d0=1e7 … --kappa1=0.6282493` | 0 | closes 1.1, ρ_max = 0.00889999947 |
| `b8m_h8.py 4 73.89 … --d0=1e7 --kappa1=0.6282493` | 0 | δ equal to the record |
| `b8m_lc.py 4 73.89 … --lip --zb=0.0089` | 0 | closes 0.990, θ = 0.78699, d₀ = 3.586e6 |
| `b8m_lc.py --lipcheck=b8m_lc_lip_zb0.0089.json` | 0 | θ = 0.7870 |
| `b8m_lcj.py --log=lc.log --zb=0.0089` (and with u\* = 0.00850084) | 0, 0 | θ = 0.18783 `PROVED` |
| `b5_label.py --ZL=0.00850084` and `check` (with u\* = 0.0085) | 0, 0 | ε_L = 0.37299; `PASS` |
| `b7_adjoint.py adjoint --box=b7_box.json --xil=0.0922` | 0 | χ equal to the record |
| `b5_jump.py --flow=…` and `--mutate=sum` | 0, 0 | C_E = e^{71.8642}; caught |
| `b7_ift.py …` and `--mutate=JD` | 0, 0 | n₀ = e^{84.75}, C₇ = e^{62.816}; caught |
| `wrap_prose.py --since origin/main`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py` | 0 each | |

## Not done

- A second computation of the forcing constants R_Φ, R_C, T_F: Lemma 3's residual was not rederived, and my C-row forcing
  uses the record's R_tot and RC_tot and my reconstruction of its C-sum pad (pad 0 to 2: ±1 % of the chain).
- No rerun of B5′ inside `b5_flow.py` at Z′ = z₀/cos κ end to end (I used its data in my own flow, +0.44 %).
- `b8m_lc_numcheck.py`, the mutations of lemma LC and J, `b7_checks`, and Lean: not run.
- The path of my second computation is the record's; a different path would be a different test.
- The comparison rule (item 3) was not kept in the strict form: I had read the record's JSON, with its sum and its trace,
  before I wrote the script, and I set the upper bar 1.20 after the first run gave 1.149. Nothing was blinded.
- Process limit: for about a minute at 22:10 six Python processes were running (limit 4); I killed two.

## Wrong or stale in the notes

See findings 1, 2, 6 to 8. `proof/B_chain.md:1083` writes Z′ = z₀ where Z′ = z₀/cos κ is needed.

## Proposed findings row (399 characters)

F85x. (#366 review) B_chain §16, n0 = e^84.75, C7 = e^62.82: certified, conditional on Braaksma and on rerunning B5(1) at Z' = z0/cos(kappa) = 0.0020935 (the stored run at Z' = z0 does not reach the ray's start; the rerun certifies, sum +0.4%, n0 unchanged). A second flow computation gives 8338 and 5526 against the record's 9579.7. b5_flow.py's controls miss a wrong Jacobian block (-14%).

## Proposed issue comment

Review of §16 (reviewer, #366). Verdict: no step breaks the claim; n₀ = e^{84.75}, C₇ = e^{62.82} are certified conditional
on Braaksma and on one repair. R (B5(1) at the outer radius) was run at Z′ = z₀ = 0.002, but in `b5_bounds` Z is the
working radius and the boundary ray of 𝒲⁺ reaches only |z| = Z′ cos κ; the flow starts at 0.002, so it needs
Z′ = z₀/cos κ = 0.0020935. That run certifies; it raises x′_P by 5.6 % and my flow sum by 0.44 %; the degree test's
ln n goes from 84.689 to about 84.693, so the grid value 84.75 stands.
Reruns reproduce B8/(H8), B5(1), LC (θ 0.78699), J (θ 0.18783), L, P (χ equal), the flow (9579.66), B5(2), B7. A second
flow computation (own series, Jacobian, path, Gauss–Legendre integrator; `b5_flow_check.py`) gives 8338.4 for the
record's panel recursion and 5525.6 for the exact flow; the record's 9579.7 is above both, 10.6 points from its
quadrature envelope (8568.5 with `--node=0.1 --nodearc=0.002`). The controls of `b5_flow.py` pass three mutated codes
(C ← C block −1.7 %, P ← Φ coupling −13.8 %, `--rcf=0.9`); the path-gap control works. Assembly in arb reproduces
ln C_E = 71.8642, ln C₇ = 62.8157; B7's degree test dominates. Details: `notes/B_chain_review16.md`.
