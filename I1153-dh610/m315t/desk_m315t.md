# m315t: four start builds, no Newton calls (t5's order, 2026-12-10)

Predictions written 02:16 UTC, before any build. Code: `wip/i1153-renode` 3a49079c (a449041d plus main's 4b7c45fb `--delta0 quad`
cherry-picked; a merge of main conflicts in `hp/src/python.rs` and `qd_residual.rs`, and a cherry-pick keeps the kernel of every
earlier #1153 run). Nodes Z1 Z2 Z3 = `m317r` 3.016, `m317r` 3.017, `m318br` 3.018, the failed 3.015 build's.

Basis: the series' Delta0 is off the converged Delta by 1.09e-4 (3.017) and 1.49e-4 (3.016), about 1.9e-4 at 3.015; the parabola's by 1.7e-5 and 1.8e-5, about 1.9e-5 at 3.015. If Delta0 dominates the start |F|, the two quad runs fall by about 8 and the series runs barely move at the half step.

| run | D | Delta0 | start \|F\| predicted | wrong if |
|---|---|---|---|---|
| s15 (control) | 3.015 | series | 2.73e-2, equal to 3 digits | any other 3 digits: the checkout or kernel changed |
| q15 | 3.015 | quad | 6e-3 (2e-3 to 2e-2) | above 1.5e-2 (p 0.3): Delta0 does not dominate |
| s155 | 3.0155 | series | 2.5e-2 (1.5e-2 to 3e-2) | below 1.5e-2: the half step alone helps |
| q155 | 3.0155 | quad | 2e-3 (7e-4 to 7e-3) | above 1.5e-2 |

Delta0 at 3.015: series 2.1388217844300002 (from the failed build's log, above the converged value by the trend, +1.09e-4 at 3.017, +1.49e-4 at 3.016); quad predicted 2.13862 (2.13860 to 2.13864). At 3.0155 quad predicted 2.13872 (2.13870 to 2.13874). B1 and B2 must pass in all four (margin 5.7e-4 to 5.8e-4 at the start). Each build about 1 minute at 10 threads.
Pass/fail rule (t5): run 1 (q15) at most 1.5e-2 resumes the march at 3.015 with `--delta0 quad`. Otherwise q155 at most 1.5e-2 marches by half steps with quad. Otherwise stop and report.

## Scored (2026-12-10 03:02 UTC; unit `i1153m315t`, 10 threads, rev 3a49079c, builds 48, 59, 61, 55 s, rc 0 all)

B1 and B2 passed in all four (margin 5.776e-4 and 5.837e-4; B2 differences 2.4e-10, 6.5e-12, 8.2e-10, 1.8e-10, bar 5e-5).

| run | D | Delta0 | start \|F\| | predicted | verdict |
|---|---|---|---|---|---|
| s15 (control) | 3.015 | series 2.138821784430 | 2.733e-2 (2.73307e-2) | 2.73e-2 to 3 digits | passed: the same 2.733e-2 as the failed start |
| q15 | 3.015 | quad 2.1386405197698096 | 2.813e-2 | 6e-3 (2e-3 to 1.5e-2) | wrong: the parabola's Delta0 (1.8e-4 nearer) leaves \|F\| as it was, 1.03 times larger |
| s155 | 3.0155 | series 2.145635331709 | 8.198e-3 | 2.5e-2 (1.5 to 3e-2) | wrong: the half step alone cuts it 3.33 times |
| q155 | 3.0155 | quad 2.1454680988904028 | 8.773e-3 | 2e-3 (7e-4 to 7e-3) | wrong (above range, below 1.5e-2) |

The hypothesis (Delta0 dominates the start \|F\|) is refuted. The start \|F\| follows P3: 8.2e-3 / 2.733e-2 = 0.300 against P3's 1.875e-9 / 6e-9 = 0.3125. The quad Delta0 at 3.015 is inside my predicted range (2.13860 to 2.13864, at its edge). My written Delta0 for q155 (2.13872) was a slip: Delta at 3.0155 lies between 3.016's 2.15221 and 3.015's 2.1386; the build's 2.14547 is that.
Rule (t5's, written before): run 1 is 2.81e-2, above 1.5e-2. Run 3 is 8.77e-3, at most 1.5e-2: march by half steps with `--delta0 quad`.
