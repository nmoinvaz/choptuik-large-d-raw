# I1201-mm5/controls2: criteria, written 2026-12-09 01:52 UTC before any run of them

Follow-up to #1201 (t5's order of 2026-12-09). Table: `tables/delta_table_added.csv` (52 rows). Code: `solver/lowd_law/`, branch `wip/i1201-controls`.

## A. What `--mutate noerr` does (analysis, then a run)

Claim to test: the verdict rule compares LOO(finite) with LOO(power) of the same weighted fit, so scaling every sigma by one constant
multiplies both LOOs by the same factor and cannot change the verdict. If so, `noerr` (all sigma = 1e-6) is not a control that can fire,
whatever the data say. Checks, all on the real rows, model C rows, windows 0.05 to 0.7:
- A1. sigma = 1e-6 against sigma = 1e-3: the ratio LOO(finite)/LOO(power) agrees to a relative 1e-6 in every window (pass). Mutant of
  this check: sigma_i proportional to the row's eps (not constant): the ratio must differ by more than 1e-3 in some window (else the check cannot fire).
- A2. Weightings sigma_i = s * (eps_i / window)^a for a = -1, 0, 1 (a = 0 is `noerr`), plus the models R, C, S: the verdict word in each of
  the 5 windows is reported. "The data prefer finite under any weighting" means: the word is finite in every window and weighting
  where the finite family's weighted LOO is at most 2n (n = rows), i.e. where the fit is at the noise level; windows whose best LOO exceeds 2n
  are listed apart, as ratios of two misfits.
- A3. Ratio and best LOO / n per cell (real data, 15 cells), from the stored json.
Reading: if A1 passes, `noerr` is the wrong control (it cannot flip the verdict by construction).

## B. Verdict-flip controls

For each window w in {0.05, 0.1, 0.2, 0.4, 0.7}: rows with eps <= w of the added table; the truth is the pipeline's own best fit of that
window under model C (`results/added/real_C.json`, best by LOO as `part2.best_by_family`):
- truth P: the P family's best fit (K, theta free in [0.02, 1.2], coefficients);
- truth finite: the finite class's best fit, the family among F, Q, L with the smallest LOO.
Delta_i is replaced by truth(eps_i) + sigma_C,i * z_i, z_i standard normal, `numpy.random.default_rng(1000 * seed + window index)`,
seeds 1, 2, 3. The columns sigma_R, sigma_C, sigma_S stay as the real row has them. Then the same code as the real run: `part2.py real`
for R, C, S, `part2.py planted --nreal 100` for model C per window, and `summary.verdict` (10 of 15 cells in a class and planted
identification >= 90 % of that class's truths in the windows that give it, else undecided). Nothing else of the pipeline changes.
- B1 (pass): truth P reads "power" for each of the 3 seeds. truth finite reads "finite" for each of the 3 seeds.
- B2 (can fail): each control is the other's negative; a control that reads the other class, or undecided, is a fail.
  Also reported: cells per class, planted identification per window, best LOO / n per family and window.
- B3: if B1 fails for P, the rule cannot return "power" on data of these rows and sigmas, and "finite" does not stand as a discriminating
  verdict. If B1 passes for both, "finite" stands as far as the rule's power goes. It does not make the windows at which every family has LOO > 2n
  meaningful; those are reported by A2/A3.
- Not moved after the run: the window truth rule, the noise model (sigma_C), the seeds, the pass bars.
