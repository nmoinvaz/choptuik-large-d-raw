# #1230 step 2: pass rule for the planted-truth test of the across-D fit

Written before `planted_fit.py` ran on the real coordinates' sizes and availability (the code ran on made-up sizes only, as a
smoke test, and its numbers were not looked at for tuning beyond fixing two defects: an unscaled LOO flag and a
Gaussian-only error bar; see the git history of fitlib.py / planted_fit.py).

## What is tested
`fitlib.fit` (the code step 3 runs on the real coordinates): Chebyshev basis in x = 1/(D-1) on [x(20000), x(250)], least
squares at 150 digits, degree by leave-one-out (PRESS rms over the fitted D, ties to the lower degree), D 1000 left out and
predicted. Planted truth c_k(D) = size_k * g(x / x(250)), four families g (planted_fit.py): poly6 (degree 6, coefficients
0.6^j), pole_far (pole at -2), asym (factorially divergent series, 15 terms, g = 0.05), pole_near (pole at -1/12, the hard
stress case, reported only). size_k = rms of the coordinate's stored value over the D it is used at (step 1's table).
Availability per coordinate = step 1's `avail.json` (rule: held part of coordinate bounded by Cauchy-Schwarz <= 1e-21; v22 and v23
at all 22 D, the others at D 250, 300, 1000, 1291 only). Noise: Gaussian, absolute sd eps on every stored value, eps in
{1e-24, 1e-20, 1e-16}. Fits with >= 8 fitted D are the "full" class; those with 3 fitted D are "sparse" (degrees 0 and 1 only).
Three error bars are scored, none rigorous: loo_rms (all fitted D, dominated by the end points), loo_nbr (the larger held-out
error at the two D beside 1000), spread (range over the degrees within 2 of the chosen one).

## Pass rule (full class, families poly6, pole_far, asym, at every eps; 15 trials per coordinate and cell)
A "noise-limited" cell is one whose median loo_nbr / eps <= 10.
1. Accuracy. In noise-limited cells the 90th percentile of |pred - truth| / eps is <= 10.
2. Error bar. An error bar is "valid" if |pred - truth| <= 3 x bar in >= 90% of the trials of every full cell of the three
   families and every eps. The verdict may quote an error bar only if one is valid; it then names which (loo_nbr, loo_rms or
   spread). If none is valid the verdict quotes none.
3. Detection. The mutation (one fitted D shifted by 10 eps, cycling through every fitted D) is caught if that D has the largest
   |standardized LOO error| (e_loo sqrt(1 - h)) and it exceeds 5x the median of the others. In noise-limited cells the interior
   shifts (not the two smallest or two largest D) are caught in >= 90% of trials, and the unmutated fits flag a D in <= 10%.
   End-point shifts are reported, not scored (an end point's own fit absorbs part of the shift; the power is lower there).
4. Sparse class and pole_near: reported, not scored. The sparse class has only 3 fitted D, so no detection is possible.
The test passes if 1, 2 (for at least one error bar) and 3 hold. If it fails, the failing cell is reported and the fit's
output on real data is not used for a verdict beyond "the fit does not recover planted truth here".

## Controls
- The mutation of rule 3 is the control: it must be caught in the cells where the rule says so (a detector that never fires,
  or always fires, fails rule 3's two halves).
- `fitlib.py` selftest: an exact degree-5 polynomial predicted at a left-out D to < 1e-100 (done: 3e-151).
