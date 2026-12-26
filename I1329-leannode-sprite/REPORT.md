# leannode REPORT (#1329, FORMAL.md rows 85 to 87): C(N) is continuous and has the pole of the normal form

Branch `wip/i1329-lean-node` (on `wip/i1329-lean-center`), commits `lean: ...`. Start 2026-12-26 03:36 UTC (`start.txt`).
New: lean/DSS/EchoFreeCont.lean, EchoFreeFlow.lean, EchoFreeSlowCont.lean, EchoFreeUnif.lean, EchoFreePole.lean (5 import lines in DSS.lean);
review/Axioms_leannode.lean, MustFail_leannode.lean, _2, _3, check_leannode.py. Paste text (rows 85 to 87, README, check list): ~/outleannode/rows.md.

## Proved (no sorry, no new axiom, warningAsError on, `lake build` of the five modules exit 0)
`NormalFormData n (Cc n) k₀` of row 57 is now a **theorem**, with C the center's constant, not an arbitrary function; nothing is left as a hypothesis of Theorem 1 (b).
1. **Item 1, uniform constants (neighborhoods of N₀, not compact intervals):** `center_start_unif` (one x₁, δ: x < c, 0 < χ, yχ < 1, g > 0, dy/dx < 0 for |a − a₀| < δ, (y,χ)(x₁)
   continuous in a), `slow_unif` (one gap c, radius ρm < `slowRho`, bound for `slowB`, ψ₀(w;N) continuous in N for w < ρm), `decay_unif`, `cone_s_decay_explicit`, `s_decay_explicit`
   (one T = max (2/w₁^ε, Y²) in ψ² ≤ T w^(1+ε)), `H_bound_explicit` (|H − N/w| ≤ `Lf n N T` w^(ε−1)), `Lf_cont`, `aof_cont`, `coeff_cont_built`, `ev_joint`.
2. **Item 2, `Cc_continuousAt`:** for 1 < n, N₀ > n/2, N₀ > 1 not whole, `Cc n` (the limit of (ψ_c − ψ₀)/w^N along every `ValidCenter`; `center_const_exists`, `Cc_spec`, `valid_agree`: independent of x₁)
   is continuous at N₀; `Cc_continuousOn_gap`: on every (k, k+1), k ≥ 2, 1 < n < 4. Parts: `flow_compare`/`flow_cont` (Grönwall in the cone), `rate_lemma`
   (|r − C| ≤ (L R/ε) w^ε), `dev_explicit`, `cont_of_rate`.
3. **Item 3, `pole_limit`:** for 1 < n < 4, whole K ≥ 2: C(N)(N − K) → −`Rk n K`/2 as N → K, N ≠ K (both sides). `pole_bound_at`: |C(N) + a_K(N)| ≤ M near K, a_K = R_K(N)/(2(N − K)).
4. **Item 4:** `normalFormData_Cc` (ξ₀ = 1, η = 0, ρ(N) = 2(N − k) C(N), ρ(k) = −R_k) and `echoFree_zeros_center`: for 1 < n < 4, k₀ > 1, k₀ > 2/(4 − n), one zero of `Cc n` in every (k, k+1), k ≥ k₀, strictly increasing, unbounded.

## How item 3 was done (the brief's route does not work as written)
The brief's "ψ₀ − a_k (w^k − w^N) stays bounded" fails: a_j for j > k are proportional to a_k, and the proved radius `slowRho` is about c|N − k| → 0, so the slow curve is no uniform reference
(and the deviation machinery of `center_curve_deviation` is not uniform at the pole). Instead ψ_c is compared with **Φ = P + a_K (w^K − w^N)**, P = Σ_(i<K) a_i w^i: its residual is
≤ M w^(K+1) w^(−1/2) uniformly (`Epoly_resid`: the coefficients of the residual of the cut series vanish below K by the recursion, equal R_K at K, vanish from 3K on; `EPhi_abstract`),
q = (ψ_c − Φ)/w^N has q′ = h q + f, |h| ≤ L w^(ε−1), |f| ≤ M w^(−3/4) (`rderiv_forced`, `pow_bound`), so q² is bounded (`forced_bound`: (1+q²) exp(2(L/ε)w^ε + 4M w^(1/4)) is monotone).
Then C = lim q − a_K (`tail_bound`: ψ₀ − P − a_K w^K = O(w^(K+1)) at fixed N), so |C + a_K| ≤ M and C(N)(N − K) = −R_K(N)/2 + O(N − K). No two-variable normal form, no contraction, no log terms.
`check_leannode.py` (e): at n = 2, R_2 = 12, C(N)(N − 2) = −6.07, −5.88 at N − 2 = ±0.01 (error ≈ 7|N − 2|).

## Checks (exit codes)
| check | result |
|---|---|
| `lake build` of the five modules (real `import Mathlib`) | exit 0, "Build completed successfully (8940 jobs)" |
| `review/Axioms_leannode.lean` (`import DSS` replaced by `import DSS.EchoFreePole`) | exit 0, 62 declarations, only propext, Classical.choice, Quot.sound |
| `review/MustFail_leannode.lean`, `_2`, `_3` (same replacement) | exit 1 each, 11, 23 and 44 errors (the headers' counts); every `wrong_*` gives at least one; no unknown-name error |
| `python3 ~/covstatic.py ~/wleannode EchoFreeCont,EchoFreeFlow,EchoFreeSlowCont,EchoFreeUnif,EchoFreePole leannode` | 62 theorems, 62 printed, 62 breaks, the four lists empty |
| `~/venv/bin/python review/check_leannode.py` | exit 0; `--mutate=` eq3, jump, cone, dyc, ode_sign, Cjump, rate, pole: exit 1 each (25 s per run) |

## What failed / findings
- The proof of `pole_one` needs `set_option maxHeartbeats 1000000` (one declaration; the `nlinarith` calls with a big context were replaced by `calc`, 130 s to 17 s).
- Mathlib's import takes 8 to 25 minutes cold here: edits were checked through a persistent Lean language-server worker (python LSP client), 1 to 60 s per edit; the files were then built once with `lake build`.
- `NormalFormData` of row 57 is only a reformulation of "continuous on (k, k+1) and the two limits" (any such C satisfies it with ξ₀ = 1, η = 0): its `rep` field carries no content beyond the limits (`Cmodel_data` shows it is satisfied by a model). The content is in `Cc` being the center's constant and in `pole_limit`.
- C = 0 means ψ_c = ψ₀ near the node (`center_curve_deviation`): the plane statement, not yet smoothness of the field in x.
- A statement chosen over the brief's: constants are uniform on a **neighborhood** of each N₀ (continuity is local); a compact-interval version would follow by covering and was not stated.
- No statement of the note is wrong. The note's step 2 "C continuous between integers" and step 3 hold as written once C is the limit of (ψ_c − ψ₀)/w^N and the reference is Φ.

## What of Theorem 1 is still not in Lean
| piece | status |
|---|---|
| E1–E4 are the Einstein–scalar equations | the note's transcription |
| lift of the plane curve to a solution of E1–E4 in x (x finite at the cone, analytic along an analytic curve); the glue χ(y) on (1, ∞) | **not in Lean** |
| Poincaré's/Dulac's normal form | not proved, not needed (rows 69, 86 prove the statements of steps 2 and 3 directly) |
| center's solution, start in the cone, ψ → 0, (S4), slow curve, deviation C | proved (rows 56, 67, 68, 69) |
| C continuous between whole numbers; the pole C(N)(N − k) → −R_k/2; the zeros | proved (rows 85, 86, 87; signs of R_k: rows 55, 57) |

## Next
1. The lift of the plane curve to x (d ln x/d ln y = 1/(q − 1), q → Q by `center_s_decay`) and the glue χ(y): the last non-Lean steps of Theorem 1.
2. A compact-interval statement of the constants (covering of [N₁, N₂] by the neighborhoods), if row 85 should say "for all N in [N₁, N₂]".
3. Split `pole_one` into the three lemmas it contains (pointwise facts, H bound, forced bound) to drop the heartbeat option.
