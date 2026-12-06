# I1203-mm5/fits: step 4, fits of γ(ε), ε = D − 3. STOPPED at P1: the planted truths failed; no fit was run on the real γ

Machine: mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203. Rules: `../criteria_fits.md` (written before any fit) and `../criteria_fits_amendment1.md` (a reader fix, before any fit). Code: `fit_gamma.py`, sha256 dcf71169019fba5de2e69b29d0571aa6f7225340c3cac416c2fd8ca6d93a9e15.
Run 2026-12-06 00:36 to 00:46 UTC by the clock. Interpreter `~/venv-i1157`, one BLAS thread per process.

## Result

**P1 failed: T0 with c = −0.1 (γ = A ε^p (1 − 0.1 ε), a power law through zero) is called NEGATIVE in 100 of 100 draws at sd 1e-7.** By the rule written before the run the work stops: `real` was not run, and tau, the windows and the bars were not changed.
So no verdict on the real γ exists, and none is quotable. The real table (`table_gamma.csv`, nine points) was read by the `table` command only.

Planted truths (`planted.txt`, `planted.json`), tau 0.02, 100 draws per row. The columns are how many draws gave each call.

| truth | sd | ZERO | POS | NEG | OPEN | wrong | median γ0 range over the 16 windows |
|---|---|---|---|---|---|---|---|
| T0 c = 0 | 1e-7 | 100 | 0 | 0 | 0 | 0 | [−0.0000, +0.0000] |
| T0 c = 0 | 1e-5 | 100 | 0 | 0 | 0 | 0 | [−0.0002, +0.0003] |
| T0 c = −0.1 | 1e-7 | 0 | 0 | **100** | 0 | **100** | [−0.1802, −0.0232] |
| T0 c = −0.1 | 1e-5 | 0 | 0 | 100 | 0 | 100 | [−0.1802, −0.0230] |
| T0 c = −0.25 | 1e-7 | 0 | 0 | 0 | 100 | 0 | [−5.9648, −0.0704] |
| T0 c = −0.25 | 1e-5 | 0 | 0 | 0 | 100 | 0 | [−5.9648, −0.0704] |
| T1 γ0 = 0.03, 0.05, 0.10 | 1e-7 and 1e-5 | 0 | 100 | 0 | 0 | 0 | γ0 recovered to 4 decimals at 1e-7 |
| T2 γ0 = −0.03, −0.05 | 1e-7 and 1e-5 | 0 | 0 | 100 | 0 | 0 | γ0 recovered to 4 decimals at 1e-7 |

P2 (power): POSITIVE and NEGATIVE are quotable by the rule (every T1 and T2 truth reached its class in 100% of draws); ZERO is not (T0 c = −0.1 reached it in 0%). That is moot after P1.
The coverage of the true exponent by the 16-window spread was 0.71 (T0 c = 0), 0.00 (c = −0.1, −0.25) and 0.78 to 0.89 (T1, T2). It is a spread over fit choices, not an enclosure.

What the failure says, on planted data only: with the nine ε of the table (0.044375 to 1) a power law through zero with a 10% curvature at ε = 1 gives OFF fits with γ0 from −0.18 to −0.023 in all 16 windows, and the least negative is 0.003 past tau. So the sign of OFF's γ0 cannot tell a curved power law through zero from a negative offset, at the curvature the planted check allows. The T0 c = −0.25 truth is OPEN because some windows end at a bound (γ0 down to −5.96). It does not say what the real γ does.

## Controls (each must fire; `planted_rc.txt`)

| control | result |
|---|---|
| `planted --mutate=tau0` (`planted_mutate_tau0.txt`) | rc 1: T0 c = 0 is called wrong in 21 of 100 draws (with tau 0 a γ0 of either sign is no longer ZERO), ZERO power 0.00. Fired for the intended reason; T0 c = −0.1 fails as in the main run |
| `planted --mutate=noneg` (`planted_mutate_noneg.txt`) | rc 1: T2 (γ0 = −0.03, −0.05) is called ZERO in 100 of 100. Fired for the intended reason. With NEGATIVE folded into ZERO, T0 c = −0.1 is "ZERO" in 100 of 100, which confirms that the main run's wrong call is the NEGATIVE class |
| `table --mutate=gamma` (`table_mutate_gamma.txt`) | rc 1, "gamma != 1/lam to 1e-15 (5.44e-09)" |
| `selftest`, `--mutate=tau0`, `--mutate=noneg` | rc 0, 1, 1 (`selftest*.txt`) |
| a table without the ε 0.075 row (`table_short_control_*.txt`) | `planted` and `real` rc 1 |
| `real --mutate=swap --compare=` | not run: `real` is not run |

## Files

| file | what |
|---|---|
| `fit_gamma.py` | the code (amendment 1's sha256 above) |
| `inputs/` | the three input CSVs: `gamma_tau_lowD.csv`, `delta_dd_lowD.csv` (code repository, origin/main 92b0a812, verbatim) and `grid_gamma.csv` (`../grid/`, 12 rows) |
| `table_gamma.csv`, `table.txt` | the nine γ (and the inputs' sha256 in the last rows) |
| `run_planted.sh`, `launch.txt`, `planted_rc.txt`, `run_planted.log` | the launches and exit codes (the first launch, 00:39:49 UTC, died in `read_table` before any fit; amendment 1) |
| `planted*.txt`, `planted*.json` | the planted runs and their two controls |

Reproduce, from this folder: `python -I fit_gamma.py table table_gamma.csv --grid=inputs/grid_gamma.csv --tau=inputs/gamma_tau_lowD.csv --lowd=inputs/delta_dd_lowD.csv`, then `python -I fit_gamma.py planted table_gamma.csv planted.json --procs=5` (about 4 min on 5 processes, rc 1).

## Open

Step 4 as registered ends here. Any other test of γ → 0 (a law with a curvature term, a smaller ε window) would be a new design: written down before it runs, with its planted truths, and it would say that this planted run was seen first. t5 decides.
