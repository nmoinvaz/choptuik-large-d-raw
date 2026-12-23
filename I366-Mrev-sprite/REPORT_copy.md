# REPORT: review of the proof of (M), (N) and (S1) (#366), t5

Start 2026-12-23 14:16 UTC (`start.txt`); finished 2026-12-23 15:17 UTC (`date -u`). Branch `wip/i366-M-review` from e14ce2129.

## Verdict

**No step of `proof/B1_ustar_M.md` fails. (M) holds for chains A, B, C, D for every real n ≥ e^{L0} and every p in B5's complex box.**
Better than the note: (S1) is not a hypothesis. With the weights w_P = ρ/2, w_C = 0.01ρ in the row sums, the crude Groenwall
bound along rays from the arc closes at n = e^{L0} itself:

| chain | G | ln n1 | L0 | ln(bound/half ball) at e^{L0} |
|---|---|---|---|---|
| A | 14.97 | 28.39 | 73 | −44.61 |
| B | 23.24 | 36.66 | 67 | −30.34 |
| C | 27.93 | 41.52 | 65 | −23.48 |
| D | 6.58 | 19.99 | 78.5 | −58.51 |

So steps 0, 1, 5 of the note prove (M); the maximum principle, F′ and H2 as boundary data, and (N) are not needed. They are correct.
(N) is proved (review §2.1). Without the weights G ≈ 1.5×10³ to 2.7×10³ (finite), which is why the earlier notes called a crude bound
hopeless. Status: *certified* (python-flint; own code, not independently reviewed), (M) for the whole complex box, not only real p in K_f.
Theorem B(1) at one harmonic: n ≥ e^{73.0}, e^{67.10}, e^{65} for A, B, C (D: e^{78.5} without (M)); conditions in review §4.

## Branch commits (`git log e14ce2129..HEAD`; patches in `~/out366m/patches/`, 0001 to 0010)

```
1bc24648 b1_ustar_M_rev: the crude Groenwall constant of (S1), with a planted check
919e247d b1_ustar_M_rev: Jacobian-bound check against double precision, record
839c6dca b1_ustar_M_rev_numbers: the three numbers of b1_ustar_M.py, other code
cf6eb16d b1_ustar_M_rev: print the unweighted estimate of G
35685e99 proof: B1_ustar_M_review, draft
993915be b1_ustar_M_rev_exact: exact-system test of the crude bound; exempt in check_la_sites
b6b4bf80 b1_ustar_M_rev: the b-mode's own Lipschitz term; exact test caps its start
b4c6914f proof: B1_ustar_M_review, the verdict on (M), (N) and (S1)
b9bb227d b1_ustar_M_rev: compare the Jacobian bound with samples on the half ball's boundary
f90e09a5 check_la_sites: exempt the sampled Jacobian check of b1_ustar_M_rev
```

Files: `proof/B1_ustar_M_review.md` (116 lines), `solver/proof/b1_ustar_M_rev.py` + `.json`, `b1_ustar_M_rev_numbers.py` + `.json`,
`b1_ustar_M_rev_exact.py`, `SOFTWARE.md` (generated folder count), `solver/proof/check_la_sites.py` (exemptions, see below).
Raw folder for t5 to copy: `~/out366m/I366-Mrev-sprite/` (README, derivation, logs, records, `commands.log`).

## Commands (cwd solver/proof unless noted; `commands.log` has the decisive line of each)

| command | exit | decisive line |
|---|---|---|
| `b1_ustar_M_rev.py --json=...` | 0 | "all checks pass"; G 14.974, 23.239, 27.929, 6.576; smallest J/derivative 1.01 |
| same, `--mutate=stiff` / `domain` / `ball` / `jac` (`--nth=24 --nr=2`) | 1, 1, 1, 1 | e^{11.83} against e^{−7.40}; R_out leaves D (1.0200); \|C−1\| = 3.06; ratio 0.0106 |
| `b1_ustar_M_rev_numbers.py`; `--mutate=ball` / `domain` / `arc` | 0; 1, 1, 1 | worst e^{−47.60}, e^{−35.13}, e^{−29.40}, e^{−57.08} |
| `b1_ustar_M_rev_exact.py --chain=A,B,C --theta=0`, `C 0.8`, `C 1.8708`, `B 1.2` (3 min each) | 0 each | N_end/pred 1.0000000, 0.9999999, 0.9999999, 1.0000001, 1.0000000, 1.0000005 |
| same, `--chain=C --theta=0 --mutate=stiff` | 1 | exact N_end = inf against 0.001053 |
| `b1_ustar_M.py --nocells` (the note's script, read-only check) | 0 | all pass |
| `wrap_prose.py --since e14ce2129` (root) | 0 | 0 of 171 files gained prose lines over 120 |
| `check_links.py`; `make_doc_index.py check` (after `write`); `check_csv_makers.py` | 0; 0; 0 | 1728 links, 0 broken; pass; 298 CSVs |
| `check_la_sites.py` (and `--selftest`) | 0 (0) | 2351 sites, 2351 exempt, 0 left, 0 stale |
| **`proof_status_lint.py` (root)** | **1** | `proof/B1_ustar.md:18`: "(M), is open here". **The same at e14ce2129 (checked in a worktree).** |

`proof_status_lint.py` is the one command I could not make exit 0: its only line is in `B1_ustar.md` (not mine to edit) and fails at the
base commit. Minimal fix (for t5): in B1_ustar.md:18 replace "(M), is open here (§2; its proof is [B1_ustar_M.md](B1_ustar_M.md))" by
"(M) was open (§2; proved in [B1_ustar_M.md](B1_ustar_M.md), reviewed in [B1_ustar_M_review.md](B1_ustar_M_review.md))".
`check_la_sites.py` needed exemption entries for my double-precision controls, so I edited that file (one block, lines near
`review_366/arc_numbers.py`; a second small edit for `jacobian_sampled`), as earlier reviews did (commit 708920d5). `make_doc_index.py write` changed
SOFTWARE.md's folder count (198 to 201 files in solver/proof).

## Forecasts (`forecast.md`, scored there)

The exact test at θ = 0: time 3 to 8 min (right: 98, 144, 174 s with three jobs on 4 processes); ratio 0.8 to 2 (got 1.0000000: at that size the
nonlinear terms of the exact system are 10⁻⁷). G(C) 25 to 60 (27.93). Run time of the whole S1 script 30 s (24 s).

## Not done

- No second implementation of `b1_ustar_M_rev.py`; its Jacobian bounds are `b5_bounds.cell_jac`/`b5_formulas.jac_blocks` (shared with B5(1), reviewed
  there), checked against double precision at the cell centres and, on every 19th cell, at 40 states on the half ball's boundary (smallest ratio 1.01).
- (N) is proved by hand, not run. Chains at M = 3 not touched. Complex n not considered.
- The exact test is at ln n = 70 (the b-mode slaved, as `b1_ustar_M_routes.py`), not at e^{L0}; it tests the linear flow and the nonlinear terms at the
  size of a third of the half ball, not the ε-parts.

## Anything wrong in the notes (not fixed)

1. B1_ustar.md §0 (lines 10–12 and the conditional list) and §2 "Open (M)": "(M) conditional on (N) and (S1), not reviewed" and "G of order 10³" are superseded.
2. B1_ustar_review.md §2: "crude Gronwall fails (the P–Φ loop gain)" is true for a plain norm only.
3. B1_ustar_M.md §3 step 1: "G ≈ 90, n₁ ≈ e^{130}" is a guess (computed 15 to 28; n₁ below e^{L0}); the cap "(1/s₀ − 1/ρ)/2 ≤ 59" should be (1/s₀ − 1/g) cos θ/2 ≤ 20.3
   (C). §5: "the largest maximum is H2's" is wrong for D (γ′ C, e^{−57.1}; H2 e^{−60.0}).
4. `j1_h2.py` hard-codes `--rp=0.141` ("as chain C") for every chain; its record has no r_p; B5(1) at the arc is r_p = 0.14, F′ is 0.139. One function only through the lateral sum.
5. `notes/PROOF_QUEUE.md:19` quotes both e^{79.55} and e^{84.60} as Theorem B(1)'s threshold. B1_ustar_M.py's `cells2d` does not read `ok`/`dom_ok` (fine, undocumented).

## Proposed findings row (386 characters; status word *certified*)

(M) of Theorem B(1), one harmonic, holds for chains A, B, C: on every ray from the arc the outer solution stays in half the state ball for every n >= e^L0, by a weighted Groenwall bound (G = 15.0, 23.2, 27.9; certified, python-flint, own code unreviewed). So B(1) holds for n >= e^73.0, e^67.10, e^65, C7 = e^50.853, e^45.819, e^43.477, given Braaksma's theorem and J1_lemma 8's inputs.

## Proposed issue comment

Review of the proof of (M): branch `wip/i366-M-review`, `proof/B1_ustar_M_review.md`. No step of B1_ustar_M.md fails. Part 1 (blind) agreed on the route; I missed the weights.
(S1) is not needed as a hypothesis: along rays from the arc a Groenwall bound with the weights ½ρ (P) and 0.01ρ (C) has G = 15.0, 23.2, 27.9 (6.6 for D) for chains
A, B, C, so it closes at n = e^{L0} itself (n₁ = e^{28.4}, e^{36.7}, e^{41.5}); python-flint, every n ≥ e^{L0}, every p in the complex box. A plain norm gives about 2.7×10³, which is why
it looked hopeless. So (M) follows from the sweep alone; the maximum principle, F′ and H2 as boundary data and (N) are correct but not needed, and (N) is proved in the review. Controls:
`--mutate=stiff|domain|ball|jac` exit 1; the exact system integrated along a ray from a worst start matches the linear flow to 10⁻⁶. The three numbers of `b1_ustar_M.py` repeat with mpmath.
Theorem B(1) at one harmonic for n ≥ e^{73.0}, e^{67.10}, e^{65} (A, B, C), given Braaksma, J1_lemma §8's inputs, and the new code (not independently reviewed). Places that quote e^{79.55} and
e^{78.5}, file and line, are in review §4; none changed. `proof_status_lint.py` exits 1 at the base commit too (B1_ustar.md:18); `check_la_sites.py` got exemptions for my controls.
