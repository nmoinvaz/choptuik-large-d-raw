# I1326-win2-s1zeros: the third zero of S1 from its coefficients, planted tests and data

Machine: desktop-pc (win2), 2026-12-23 and 24.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: `solver/independent_second_zero/third_zero.py`. Result: S1 has a real zero at omega/omega_inf 1.18690 +- 0.00082, A 4.3651 +- 0.0021 (23 coefficients, differential approximants, spread over approximants).

- `step1/`: second_zero.py's numbers reproduced.
- `step2/`, `step6/`: the third and fourth zero searched on the stored nodes of I82-win2.
- `step3/`, `step_da/`: planted zeros, with lapl.py's sums and with differential approximants.
- `step4/k33, k39, k45/`: the data at 17, 20 and 23 coefficients; `data/` holds the coefficients as they were read, copied from the running job of I1326-win2-s1z. `x0_19/`: the Kummer family's second start.
- `improve/`: the search for a better estimator, planted data only. `forecast.md`: what was expected before each step.
- `REPORT-agent.md`: the agent's report. The cache of approximants (201,575 small files) is not stored.
