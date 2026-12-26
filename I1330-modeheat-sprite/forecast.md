# Forecasts (written before each table, 2026-12-26)

## Step 0: the proposition
Hand algebra (2-3 steps: f_s, (Df)_s, then both linearized equations) should agree with mode_shift_check.py. Forecast: no step fails.

## Step 1 table (solutions 1, 2; test-field eigenvalues with Re > -2.5, odd class, Im in [0, omega])
- Solution 1: 0 (phi), 0 + i w (the constant), -1, -2 (and their +i w copies), nothing else with Re > -2.5 (the odd class printed this already).
- Solution 2: those plus 0.2070 +- 1.1874i (the 2.2070 spherical pair, shifted by -2).
- Count of non-trivial (Re > -2, excluding constant and -1): solution 1: 1 (phi); solution 2: 3; matches 2k-1.
- Zeros per echo at the center: phi has 2 (harmonic 1 dominates). The constant has 0. The mode at -1 has about 2 (t-shift: odd class, like phi). Complex pair of solution 2: 2-4 per echo.
- Zeros do not rise outward from the center along a ray of fixed xi? Forecast: they stay equal or fall (Sturm); real risk: the series' radius limits how far we can go.

## Step 2: solution 3
conv.py zero third gives only the M = 3 stored zero; M 5 jumps to another branch (w/w0 0.95). Plan: take the raw-data state s3_Dinf_M21_J140.npz (v series), convert to u series (conv_center.to_u), polish with conv.py go. Forecast: eigenvalues 0.1670 +- 1.1495i, 0.7578 +- 2.2804i found to 1e-4.

## Written 2026-12-26 10:10 UTC, before any test-field run on solutions 4 to 7 (results of 1-3 are in scratch/t8.log: zeros per echo 2 for phi, 0 for the constant, 2 + 2 Im/omega for every pair)
- Solutions 4, 5 (float64, states from the raw-data repository, converted to u): the pairs of data/modes_by_solution.csv minus 2 should be found to 1e-2 or better if the polished state is good; their zeros per echo 2 + 2 Im/omega (2.47, 2.92, 3.38 for solution 4; 2.43, 2.86, 3.28, 3.72 for solution 5).
- Solution 6 (state: walk6c/Dinf.npz, M 17, J 130, omega 5.3724): top test-field pair near Re 2.33, Im 5.42 (Im/omega 1.01, i.e. at the fold), 3 zeros per echo by the formula would be 2 + 2*1.009 = 4.02. The count of growing modes 11 if the pair stays a pair or splits into two real-class eigenvalues at Im = omega with both Re > -2. Fails if the top Re is below 2.2 or above 2.45, or if no eigenvalue has |Im - omega| < 0.2 and Re > 1.5.
- Solution 7: top pair Re 2.84, Im 6.44 (Im/omega 1.148; folded 2 omega - Im = 4.78). Same failure tests with the tolerance 0.15 on Re.
- Float64 may not resolve these; then say so.
