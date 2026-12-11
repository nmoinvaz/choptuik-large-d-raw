# AC65-sprite1: the 1/d series of the cubic NLW blowup's unstable eigenvalue λ*(d), derived by a hierarchy, λ₀ to λ₄₀

Machine: a Fly sprite (sprite 1, Linux x86-64, mpmath, sympy, Python 3.14), 2026-12-11 21:15–21:41 UTC; checks rerun on an M5 MacBook Air (arm64 macOS) the same day.
Code: choptuik-large-d `solver/harmony/nlw/` (`nlw_hierarchy.py`, `nlw_symbolic.py`, `nlw_series_compare.py`, `nlw_tail_check.py`), main 34284a9c0; table `solver/harmony/nlw/data/nlw_hierarchy_lambda_k.csv`. notes/HARMONY.md, "The 1/d series, derived", states the result.

What it holds (numerical evidence, floating point at 150 to 1000 digits):
- λ₀ = 2, and each λₖ fixed by analyticity at the irregular singular point y = 0 of the order-0 operator (y = ρ²/d); λ₁ = 11 − 3√6·e^{3/2}/(√π·erfi(√(3/2))) to 190 digits.
- λ₀ to λ₄₀ (`hier_K40_N260_dps900.json`, `hier_K40_N300_dps1000.json`, two runs agreeing to 347 digits or more); λₖ₊₁/λₖ → 4, so the series converges for d > 4.

Files:
- `final_*.txt`: the final run of every check and control, each with its command and exit code (`run_all.sh`, `run_all.txt`).
- `hier_*.json`, `hier_*.log`: hierarchy runs; `hier_mut_*`: mutated runs. Other `.txt` files: earlier runs of the same checks, `pslq_lam2.txt` (no closed form for λ₂ over the stated bases), `fit_spread.txt` (the c₁, c₂ spread of the existing fit), `largeD_roots_from_csv.jsonl`.
- `mac_rerun/`: the Mac's rerun (`summary.txt`, 25 checks and controls as expected; the hierarchy at K 40, N 300, 1000 digits gives the table byte for byte, `csv_cmp`), and `indep_sum.py` / `indep_sum.log`, a review check that sums the stored λₖ with a geometric tail against the winding-count λ*(d) of `nlw_lambda_star.csv`. Paths are shortened to CHECKOUT, MAC_OUT, SPRITE_OUT and VENV.
