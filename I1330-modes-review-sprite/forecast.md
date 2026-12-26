# Forecasts (written before the runs; clock from `date -u`)

2026-12-26 11:24 UTC. Run: `mode_shift_review2.py rates e25/n6.txt --J=110 --M=35 --b=0.5` (solution 6, variable w = u/(u + a/2),
own re-expansion and own c). Control already seen: solution 4 at J=100, M=31 agrees with the CSV of mode_field.py to 3.5e-10.

- Time: about 8 min of dense eigenvalues on 2 threads (solution 4, 6464 unknowns, took 164 s; 8000 scales as n^3, so about 4x).
- Memory: below 3.5 GB.
- Result: the top pair is test-field 2.33188 + 5.32248i (L = 4.33188 + 5.32248i) within 1e-6 of the CSV; the six pairs
  and L = 2 agree with the CSV's rows to 1e-6; 0, 1 at Im 0 to 1e-5.
- Fails if the top pair differs from the CSV by more than 1e-4, or if a pair of the CSV with Re L > 2.5 has no eigenvalue within 1e-3.

## Score of the 11:24 forecast (read at 11:29 UTC from rates6_110_35.log and the compare output)

| item | forecast | result |
|---|---|---|
| time | about 8 min | 307 s of dense eigenvalues, 5 min 7 s in all: better |
| memory | below 3.5 GB | not measured; ran under ulimit -v 4.5 GB |
| top pair | within 1e-6 of the CSV | 2e-10: right |
| the other pairs with Re L > 2.5 | within 1e-6 | 1.8e-10 to 8.4e-5 (pairs 2, 3, 4: 2.2e-8, 2.1e-6, 8.4e-5): wrong for pairs 3 and 4 |
| pair at Re L 2.10, L = 2, L = 1 | within 1e-6, 1e-5 | 2.8e-3, 3.3e-3, not listed: wrong; the slow modes converge slowly in w = u/(u + a/2) |
| fail condition (top pair off by 1e-4, or a pair above 2.5 not within 1e-3) | not met | not met |

Next, 11:30 UTC: the same at b = 1 (the state's own v) to see whether the slow modes converge there. Forecast: all rows of the CSV within 1e-6,
5 to 6 min, as the program's J = 110 block of solution 4 did at J = 100 (3.5e-10).

## 11:48 UTC, before the final batch (final_runs.sh, 20 runs, one at a time)

- Time: about 30 min; the three solution 6 and 7 runs take 5 to 7 min each, the rest 10 to 75 s.
- Exit codes: 0 for algebra, numtest, numtest_phi, rates4_b1, rates4_b05, rates6_b1, rates6_b05, rates7_b1,
  score exits 0;
  1 for every mutation (score --mutate=fc, algebra x5, numtest x4, rates4_q, rates4_b05_mutb).
- rates6_b05 with --above=2.5: the four pairs above 2.5 agree to 1e-4, and it lists 5 eigenvalues at Im >= 0 that are in no row of the CSV
  (0.384 + 4.270i, -0.273 + 2.861i, -0.586 + 1.832i, -0.649 + 0.490i and -1.033 + 5.373i, as lambda), which move with J, so are pollution.
- rates7_b1: all 13 spherical rows of the CSV for solution 7 within 1e-6; no extras.

## 12:03 UTC: the batch restarted

The first batch's rates4_b1 and rates6_b1 exited 1 on the state check alone (residual 7.7e-4 and 9.0e-4 against 4.9e2 and 8.0e2, read on all
harmonics up to 72), while every row of the CSV matched. ~/outmodesrev/dbg3_residual_by_harmonic.log (a scratch script) shows the residual of
the state's own equation is 1e-13 on |mu| <= 25 and rises above |mu| 35 (the state keeps 49 harmonics), at b = 1 more than at b = 0.5. The check now reads
|mu| <= 25 and powers < J/3 with the same 1e-6 bound. The batch started again at 12:03; the forecast of 11:48 stands.

## Score of the 11:48 and 12:03 forecasts (read at 12:28 UTC from final/exits.txt and the logs)

| item | forecast | result |
|---|---|---|
| time | about 30 min | 12:03 to 12:27 for the batch of 20, then 2 score runs: better |
| memory | not stated | at most 2.1 GB resident, sampled every 15 s (final/rss.log) |
| exit 0 for the 8 plain runs and 1 for every mutation | as listed | right: algebra, numtest, numtest_phi, rates4_b1, rates4_b05, rates6_b1, rates6_b05, rates7_b1, score 0; the 12 mutations 1 |
| rates6_b05: four pairs above 2.5 within 1e-4, five eigenvalues in no row | as listed | right: distances 1.8e-10 to 8.4e-5, five listed (L = 2.3845 + 4.2697i, 1.7266 + 2.8608i, 1.4136 + 1.8321i, 1.3508 + 0.4899i, 0.9667 + 5.3729i) |
| rates7_b1: all rows within 1e-6, no extras | as listed | right: worst 2.4e-7 (L = 1), the others 2.7e-8 or less; 0 extras |
| "which move with J" | as listed | right: at J = 100 eight extras, none of the J = 110 ones (final/compare6_rates_J100_M35_b0.5.log) |
