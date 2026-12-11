# Order (g): weak directions of J at the rn M 384 seed and at dh610's converged rn M 384 state, D 3.022. Predictions, written 2026-12-11 01:00 UTC, before any computation.

States: A = `states/seed_rn_D3.0220_M384.npz` (the rn seed of order (e): the converged M 320 state of D 3.022 resampled to M 384, nothing above k = 320; |F|_2 1.68e-3, smallest pivot 3.9e-5).
B = `inputs/spectra/rn384_D3.0220_M384.npz` (= raw I1153-dh610/rn384/rn384_D3.0220_M384.npz, aff3e979; converged by dh610's 4692a7b8 build; content to k = 384). Same D, same rn chart (K 20), same M.
No converged nh M 384 state exists (every nh M 384 solve ended with no step), so nh at M 384 has only the seed. Tool: `tools/weak_dir.py` as in order (f), w 8, 24 iterations, 14 threads, one lane, A then B.
Each ± is my estimate by reasoning, not a bound. The f64 floor of the exact |J x| is 3e-15 (order (f)); a sigma at or under it is "null".

Predictions:
1. A: sigma_1 = 3e-7 .. 3e-6 (80%), same family (centre odd block, band edge), from the smallest pivot 3.9e-5 times the M 320 ratio sigma/pivot = 0.02. Chance A is null (< 3e-15): 10%.
2. B: sigma_1 = 3e-7 .. 3e-6 (75%); null 10%; in between 15%. The operator's band-edge rows do not depend on the state's content, so B resembles A.
3. LU sigma agrees with the exact |J x| to 3x for both (control (a) passes), and F.u/|F| is at 0.2 .. 1 of the random level 1/sqrt(n) = 0.0056 or below (F of B is 1e-28 or so: uninformative; F of A is 1.7e-3: informative).
4. Controls: (a), (b) as in order (f); the mutation (x_1 replaced by a random vector) must fail them. Run at M 192 on the nh chart in order (f); not rerun on rn here (the code path is the same, K differs).

What each outcome supports (nh seed: null, order (f); nh converged state: none exists):
| A | B | supports |
|---|---|---|
| ~1e-6 | ~1e-6 | Neither seed construction nor M 384 alone makes J null. The null is specific to the nh seed: the nh chart (half-node, K 21) or D near 3.014. This run cannot split chart from D. |
| null | ~1e-6 | Seed construction (resampled seed, empty above k = 320). D is not the cause; the nh failure would be the same cause, and a converged nh state would not show it. |
| null | null | M 384 itself (band-edge harmonics of the chart at M 384), for both. Not seed, not D. |
| ~1e-6 | null | The converged state is weak and the seed is not: contradicts my reasoning about the operator; report as a discrepancy, then look at B's content above k = 320 |

Stop: none (no Newton loop). Cap 1 h from 01:00 UTC, so 02:00. If A has not finished by 01:35, B is not started and I report A.
