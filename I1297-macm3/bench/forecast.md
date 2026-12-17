# Forecast, written before the L build and before L_1 (2026-12-17 02:4x UTC)

Claim under test (PR #1297): the f64 lanes' Taylor recursion reads 9 series per order (10 tilted) instead of main's 14, the
top order's working set at M 320 falls from 6.45 to 4.15 MB (4.61 tilted) per thread, under the M3 P-core's 4 MB of L2, and the
step is not slower than the parent's.
Basis: the #1295 A/B on this machine, same state and command (`I1295-macm3/ab_37da2258`). Cool-start calls: P (c898bc3b) 5,654.3 and
5,675.1 s (agree to 0.4%), a third P run 5,304.8 s; main's form (37da2258, 14 series) 5,852.7 and 6,235.8 s, +6.7% over the cool
P runs (+9.0% over all three); instructions -15.6%, IPC -22.5%. The PR says lean keeps 50 to 60% of 37da2258's arithmetic saving.
So: Lf (main's form) should reproduce the A/B's post; L has about 55% of the saving (instructions about -9% on P) and P's working set.

| quantity | forecast | range | basis |
|---|---|---|---|
| L build, wall (venv + hp/build.sh, low-memory recipe) | 9 min | 6 to 20 | the A/B builds took 8.3 and 8.4 min |
| L build, peak sampled tree RSS | 8.4 GB | 7 to 10 | the A/B: 8.24 and 8.39 GB |
| call s, P (P_2, P_5) | 5,650 | 5,000 to 6,100 | the A/B's cool P runs |
| call s, Lf (Lf_3, Lf_4) | 6,050 | 5,400 to 6,700 | the A/B's post, 5,853 to 6,236 |
| call s, L (L_1, L_6) | 5,300 | 4,500 to 5,900 | instructions -9% on P at P's IPC, less the IPC cost of the 10 tilted series |
| mean(L)/mean(P) - 1 | -6% | -15% to +4% | P(at most +2%, the merge bar) 0.8 |
| mean(L)/mean(Lf) - 1 | -12% | -22% to -2% | P(L faster than Lf) 0.9 |
| mean(Lf)/mean(P) - 1 | +7% | -1% to +15% | the A/B: +6.7% to +9.0% |
| each form's two calls within 2% (the validity bar) | P(all three pairs) 0.35 | | the A/B pairs: 0.4% (cool), 6.3% and 6.4% (loaded); cool starts help, the load of 7 to 82 is unexplained |
| stop bar at Lf_3 (L_1 > 1.10 x Lf_3) | P 0.03 | | |
| instructions of a run, P / Lf / L | 1.522e14 / 1.284e14 / 1.39e14 | P within 0.1%; Lf 1.25e14 to 1.32e14; L 1.33e14 to 1.46e14 | the A/B's counts agree within 0.1% per kernel |
| IPC, P / Lf / L | 2.5 / 2.0 / 2.4 | 2.3 to 2.7 / 1.8 to 2.3 / 2.0 to 2.7 | the A/B: 2.5 to 2.7 P, 1.95 to 2.03 post; load moves it |
| Jacobian share of the call | 99.5% | 99.3% to 99.8% | the A/B |
| LU s | 2.3 | 1.8 to 3.0 | the A/B |
| max resident GB, each | 1.85 | 1.7 to 2.0 | the A/B: 1.83 to 1.88 |
| F after the step | P 8.01e-28; Lf 1.563e-27; L 1.563e-27 | L and Lf in 1e-28 to 2e-27 | the A/B; L and Lf equal to 4 digits if their bits agree (P 0.8) |
| load median in a run | 7.5 | 6 to 12 | the A/B: 7.1 to 11.7 |
| share of 1-min load samples above 9 | 40% | 15% to 70% | the A/B: 21% to 64% |
| Thermal Budget at a start, +120 s, median | cap, 7,000 to 14,000, 6,700 to 7,400 | | the A/B's cool starts |
| compare L_1 with L_6; Lf_3 with Lf_4; P_2 with P_5 | each passes | P 0.95 each | the A/B's same-kernel compares all passed |
| compare L_1 with Lf_3 (the forms' bits) | the same bits | P 0.85 | PR: the cols tests compare 1.4 million Taylor entries and the Jacobians at M 8 to 24; this is M 320 |
| compare L_1 with P_2 | the bits differ (every entry of dh and dl) | P 0.9 | main's form differed from the parent's in all 29,441 entries |
| extra: compare P_2 with the A/B's pre_1 (same kernel, other bench script) | the same bits | P 0.9 | |
| extra: compare L_1 with the A/B's post_2 | the same bits | P 0.5 | lean claims the field-wide form's bits; 37da2258 is main of 12-12 |
| the control of compare (one ulp) | fires | | by construction |
| exit codes of the L build and the runs | 0 (P 0.92) | | risk: the L venv or build fails (P 0.05), a run is killed by the battery guard (P 0.03) |
| whole schedule | 10.8 h from the first run to the last | 9.5 to 12.5 h | 2 x 5,650 + 2 x 6,050 + 2 x 5,300 s of calls, six setups of about 40 s, five cool-downs of 12 to 15 min, then the compares |

Reading rules (t5's bars, above): validity bar, merge bar, stop bar, bits. A form's two runs sit symmetric about the middle of the
order, so a linear drift cancels in each form's mean; a drift that is not linear does not, and the load here is not linear.
One pair of runs per form: no interval is quoted, the spread inside a form is the only noise estimate.

## Revision before L_1 (2026-12-17, after reading hp/Cargo.toml at bfc3be1e; no run of this task had started)

The L build is not P's crates with one change. Same rows read from `hp/Cargo.toml` and `hp/Cargo.lock`:

| | P (c898bc3b, the A/B's builds) | L and Lf (bfc3be1e) |
|---|---|---|
| multishoot | 8.0.0 | 10.1.1 (10.1.0: each thread's Taylor work reused across evaluations; 10.1.1: the implicit Taylor shifts' buffers reused) |
| multisolver | 0.7.0 | 0.9.1 |
| multidouble | 8.0.0 | 10.3.0 |

Also `c45c8fea` (the mode matrix factored in block storage) is in L's history and not in P's. The #1295 A/B compared 37da2258 with its parent
on the same crates; this bench compares L with P across the crates. So mean(L)/mean(P) - 1 measures lean plus every crate and hp change
between c898bc3b and bfc3be1e, and says nothing about lean alone. mean(L)/mean(Lf) - 1 is clean (one binary, one environment variable),
and so is the stop bar. My forecast that W40's kernel (multishoot 10.1.1) took Newton steps 1.39 to 1.44 times W5's (7.2.0), which the A/B
could not reproduce with 37da2258 alone (+6.7% to +9.0%), is evidence that the crates cost time here.

Rows changed (the first table's other rows stand; both versions are scored):

| quantity | first forecast | revised forecast (range) | basis |
|---|---|---|---|
| call s, Lf | 6,050 | 6,900 (5,800 to 8,500) | A/B post 5,853 to 6,236 plus the crates |
| call s, L | 5,300 | 6,300 (5,000 to 8,000) | Lf less about 10% |
| mean(Lf)/mean(P) - 1 | +7% | +22% (0 to +50%) | |
| mean(L)/mean(P) - 1 | -6% | +11% (-12% to +40%) | P(at most +2%, the merge bar) 0.3 |
| mean(L)/mean(Lf) - 1 | -12% | -10% (-20% to -1%) | the lean change alone: P(L faster than Lf) 0.9 |
| instructions of a run, Lf / L | 1.284e14 / 1.39e14 | 1.28e14 / 1.37e14 (each within 8%) | the crates change the instruction count too |
| max resident GB, L and Lf | 1.85 | 2.5 (1.9 to 4.0) | W40's run was 0.86 GB above W5's |
| compare L_1 with the A/B's post_2 | the same bits, P 0.5 | the same bits, P 0.2 | multidouble 8 to 10 changed divide and other roundings |
| compare P_2 with the A/B's pre_1 (same build) | P 0.9 | P 0.9 | |
| each form's two calls within 2% | P(all three pairs) 0.35 | 0.3 | |

## Revision 2 before L_1 (t5's m427, 2026-12-17): the bars change, the forecast of the numbers stands

Replaces m425's bar (2); bars (1), (3), (4) stand.
(2) merge bar, on L against Lf (one binary, one environment variable, so the lean change alone): mean(L) <= 0.97 x mean(Lf), i.e. at least
-3.0% of time, beyond the 2% validity spread and about half of 37da2258's +6.7% on cool starts. mean(L) above mean(Lf): no-merge verdict.
Between the two (-3.0% to 0): INCONCLUSIVE, t5 decides.
(5) L against P is reported, not judged, and named "lean plus every crate and hp change since c898bc3b" in the table and the README. The P
runs measure how far the crates moved the step since the W5-era kernel; their compares against the A/B's pre_1 are informational.

| quantity | forecast | basis |
|---|---|---|
| mean(L)/mean(Lf) - 1 | -10% (-20% to -1%), as revision 1 | |
| merge bar (2) met: mean(L) <= 0.97 mean(Lf) | P 0.8 | the middle of my range is -10%; the lean change keeps 50 to 60% of 37da2258's saving and P's working set |
| no-merge (mean(L) above mean(Lf)) | P 0.05 | |
| inconclusive (-3.0% to 0) | P 0.15 | |
| validity (1): each form's two calls within 2% | P(all three pairs) 0.3 | the load is not controlled |
| the verdict is a merge-bar pass with validity holding | P 0.25 | 0.8 x 0.3, with some positive dependence: 0.25 to 0.3 |
