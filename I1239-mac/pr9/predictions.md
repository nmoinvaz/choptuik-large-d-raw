# PR 9 (anm_run.coefficients on anm::series_with): predictions, written before the run

- `series_check.py --threads=4` (lowD_D4.0000_M48, N 8; cases plain, norefine, held): exit 0, every z_1..z_8 bit for
  bit (the same jet calls, LU, products and double-double sums).
- `--mutate=kappa`: exit 1, every order's z_k differs (the jet's horizon rows changed).
- Cost: 8 orders of jets and 2 products each per engine at n = 1921; a few minutes.
