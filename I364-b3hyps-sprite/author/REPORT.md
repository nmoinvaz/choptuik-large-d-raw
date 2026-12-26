# Report: the named hypotheses of Theorem B(3) (#364), t5

Branch `wip/i364-hyps` in `~/w364hyps`, from a88d5ab5f. Started 2026-12-26 13:41 UTC, finished 14:21 UTC (`date -u`).

## Verdict

No row is false as used. Five rows are closed or turned into numbers; H1 stays cited.

| row | result | status |
|---|---|---|
| H9 | sigma(Y)_mu = conj Y_-mu with z -> zbar commutes with the model, the secant matrix with its segment, the label and (by uniqueness of the Volterra solution) the exact tail map. The sign is fixed by the real profile, not by the equations. | *proved* |
| H10 | the degree step is proved from the statement; sigma_min = 0.81309 in balls by a second program (true norm 0.81412); the review's 0.806 is valid. | *proved* |
| H7 | (S1)'s n1 is a number: ln n1 = 71.7, 127.3, 185.0 for the three stages. **n1 below e^100 does not follow** for stages 2 and 3, so (M) needs the descent in n, hence (N), which I prove by hand. | (S1) *certified*, (N) *proved* |
| H4 | A2: the factor is 1.04, not 10^6. A4: certified delta(M = 3) <= (1, 200, 10, 20) from ln n = 66 and decreasing; the super-solution is monotone in delta. | *proved* |
| H8 | the rest of l~ from Lemma L's integral formulas: 2.40e-7, 5.71e-7 against the bridge's 1.26e-6, 2.99e-6. | *proved* |

**ln n0 (degree test) goes from 102.5 to 101.54 (exact sigma, tail, slow start, b7_M3's l~) and to 101.16 with the new l~
(4.49e-6 with the tail). Krawczyk's threshold (100.7, 100.9 with the tail) can only fall.** `b7` itself was not rerun at the new L
(needs the chi forward solve and `kframe_V_ref_M3.json`, which is not in the tree).

## Commits (`git format-patch` in `~/out364hyps/patches/`, 7 files)

```
9b2746052 b3_hyps_check: print the reason a cell fails
94fd44cbb proof: wrap B3_hyps
29ebd4d05 proof: B3_hyps, the named hypotheses H9, H10, H7, H4, H8 of Theorem B(3)
c37f2f1fe b3_hyps_check: H4 conversion and delta checks, rest algebra check
193d51a06 b3_hyps_check: (S1) n1 at M = 3 and l~ rest from Lemma L's formulas
b172bf183 b3_hyps_check: H10 sigma in balls, planted norm check, two mutations
efd425c6d b3_hyps_check: H9 symmetry checks at M = 3 with three mutations
```
Files: `proof/B3_hyps.md` (200 lines), `solver/proof/b3_hyps_check.py`, an exemption block in `solver/proof/check_la_sites.py`
(`B3HYPS`, as the review's program has), `SOFTWARE.md` (doc index).

## Commands (from `solver/proof`; all under `nice -n 10`, `ulimit -v 4000000`; list in `exitcodes.txt`)

| command | exit | decisive line |
|---|---|---|
| `b3_hyps_check.py sym` | 0 | S1 1.97e-47, S2 1.53e-42, S3 5.6e-65 of scale 3e15, S4a 0, S4b 3.6e-15, S4c 2.0e-14, S4d rows 0.2956, 0.7586 |
| `sym --mutate=noreflect` / `sign` / `entry` | 1, 1, 1 | S1, S2 fail (1.2e4, 0.50); S3 fails (1.1e16); S4c fails (1.4e-4) |
| `sigma --ell=ell.json` | 0 | sigma_min 0.81309 (balls), true 0.81412; ln n0 101.541; with l~ 4.490e-6: 101.163; b7_M3's test: 102.488 |
| `sigma --mutate=entry` / `tail` | 1, 1 | sigma_min 0.78834 < 0.806; ln n0 101.274 < 101.5 |
| `s1 --nth=96 --nr=6 --json=s1.json` | 0 | ln n1 = 71.72, 127.33, 185.03 (G 56.50, 112.11, 169.81) |
| `s1 --nth=96 --nr=6 --planted=0` (5.5 min, `s1_planted.log`) | 0 | linear flow along theta = 0: ln gain 145.15 <= G = 169.81 |
| `s1 --nth=16 --nr=2 --mutate=stiff` / `ball` | 1, 1 | stiff term 0.00 below closed form 49.78; \|C - 1\| over the ball 5.02 |
| `ell --json=ell.json` | 0 | rest 2.40e-7, 5.71e-7 <= bridge 1.26e-6, 2.99e-6; Q2 5e-15 |
| `ell --mutate=rho` | 1 | rest 3.8e-6, 1.3e-5 exceed the bridge's |
| `delta` | 0 | A4 delta_Phi 198.82 ... 181.41 <= 200; A2 K_Phi = 1.0392 |
| `delta --mutate=dphi` / `kphi` | 1, 1 | delta_Phi 238.6 > 200; K_Phi 1.04e7 |
| `b8m3_sigma.py check` / `--mutate=conjF` | 0, 1 | mismatch 7e-67 (B3_scope 17.6, read) |
| lints from the root | 0 each | `wrap_prose.py --since a88d5ab5f`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`; `check_la_sites.py` in solver/proof (`lints.txt`) |

No CSV was added. The script needs no 80-bit longdouble. Outputs: `s1.json`, `ell.json`, `ell_rho.json`, `s1_planted.log`,
`exitcodes.txt`, `lints.txt` in `~/out364hyps` (not in the raw repository: they are small derived files; t5 may copy them).
No forecast file: no run took over 10 minutes (longest 5.5 min).

## Not done

- `b7` at the new L (and so Krawczyk's and ln C7's new values); a ball-arithmetic theta-maximum for sigma (float64 only as a check).
- The J1 chain's n1 (last target 0.0058); a second reader and a program for (N); (N)'s facts (a), (b) are B8_constants 4, 10 and B3_scope 15, taken.
- The outer `Y- = sigma Y+` is a definition in B5(2); the sigma-invariance of the light-cone-gauge class is B3_scope 17.6 (`b8m3_sigma.py`), read and rerun, not rederived.
- The slow-start bound d_start (J1_flow_M3_review 4), eps_L, m_boundary, chi and the sups of lemma L are inputs.
- H1 (Braaksma).

## Wrong or loose in the notes (reported, not fixed)

1. B7_M3_review.md 1 (iii'): ||L_t^-1|| is written as max_i sum_j (|A_ij| + |B_ij|). That is an upper bound; the norm is
   max_theta of sum_j |A_ij + e^{2 i theta} conj(B_ij)|. The proof needs only the bound's direction, so nothing moves (true sigma_min 0.8141 against 0.8131).
2. The same review: the slow-start term "at most 3e-4 in sigma" is 6.3e-4 with Sigma (1 + eps_L). It costs 0.001 in ln n0.
3. J1_close_M3.md 1 d: "(S1)'s stiff term alone asks for ln n >= 108". I get 49.8, 97.1, 142.8 for the three stages (and ln n1 = 71.7, 127.3, 185.0 in all). I could not reproduce 108.
4. B3_chain.md §3 and §1: "102.5 stands only with H10 ... 101.55 to 101.65" and "A2, A4 nobody": superseded by B3_hyps.md (101.54; 101.16 with the new l~).
5. `b7_M3_check.py b7` needs `kframe_V_ref_M3.json`, which is in no folder of the tree or of `~/raw` on this sprite.

## Proposed changes to proof/B3_chain.md §1 (not made)

```
| H4 | B8(3), (H8)(ii), LC(3); A2 and A4 | B3_scope 15, 16, *certified*; A2 (factor 1.04, not 10^6) and A4 (delta(M = 3) <= delta_ref from ln n = 66): [B3_hyps.md](B3_hyps.md) 4, *proved* | 2 programs; LC: no closure |
| H7 | (M) at M = 3; (S1)'s n₁ and (N) | J1_close_M3.md 1 d; n₁ = e^{71.7}, e^{127.3}, e^{185.0} (stages 1 to 3), *certified*; (N) *proved*, B3_hyps.md 3 | 1 program; (N) by hand, 1 reader |
| H8 | Lemma P(3), Ẽ, ℓ̃ | B7_M3.md 4, *certified*; ℓ̃'s rest from Lemma L's formulas, B3_hyps.md 5: 5.7×10⁻⁷ at ν = 3 | review repeats χ, C_E, ℓ̃₀; 1 program for ℓ̃ |
| H9 | antisymmetry A1 of k and A2 of L(Ψ_out), real p, and of the exact tail map | B3_hyps.md 1, *proved* | 1 program |
| H10 | the degree step with the exact constant σ | B3_hyps.md 2, *proved*; σ_min = 0.8131 in balls | 2 programs |
```
and in §3: "ln n₀ = 102.5 ..." -> "the degree test with the exact σ, the tail and ℓ̃ of B3_hyps.md 5 gives 101.16 (101.54 with b7_M3's ℓ̃); Krawczyk alone 100.7".
Verdict bullet: "... it stands only with the review's exact constant" -> "... its exact constant is proved (B3_hyps.md 2)". The 102.5 and 77.7 of the theorem
statement stay valid (they are upper bounds); a lower n₀ needs `b7` rerun.

## Proposed findings row (status: conditional)

B3 hypotheses H9, H10, H7, H4, H8 are closed or computed (proof/B3_hyps.md): the reflection commutes with model, flow and tail (H9); the degree step's constant is 0.8131 in balls (H10); (S1)'s n1 is e^185, so (N), proved, is needed (H7); eta's factor is 1.04 (H4); l~'s rest is 5.7e-7 (H8). Degree test: ln n0 = 101.2 (was 102.5). H1 and the J-arc stay.

## Proposed issue comment

H9, H10, H7, H4 and H8 of Theorem B(3) are worked in proof/B3_hyps.md (200 lines) with solver/proof/b3_hyps_check.py (5 subcommands, 10 mutations, each caught).

| row | result |
|---|---|
| H9 | the reflection sigma commutes with the model, the secant matrix, the label and the exact tail map; *proved*; the sign comes from the real profile |
| H10 | *proved* from the statement; sigma_min = 0.8131 in balls by a second program (review 0.806, valid); ln n0 = 101.54 |
| H7 | (S1): ln n1 = 71.7, 127.3, 185.0, so n1 < e^100 fails for two stages and (N) is needed; (N) *proved* by hand |
| H4 | A2 factor 1.04 (not 10^6); A4 delta(M = 3) <= delta_ref from ln n = 66; *proved* |
| H8 | rest of l~ from Lemma L: 5.7e-7 against 3.0e-6; ln n0 = 101.16 with it |

Left: `b7` at the new l~, a second reader of (N), H1.
