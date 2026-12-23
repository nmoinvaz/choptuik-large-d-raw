# Forecast before the pilot

The two large failed steps from earlier points and two shorter successes suggest
a narrow basin of convergence. Expect smaller Hermite steps to allow five more
points at the original radius. Test lengths 0.02, 0.005 and 0.001 along the circle
from the last accepted point. Require shrinking first Newton corrections, a
clear band and convergence by the existing tolerance. Check the failed guesses
and the accepted roots for a change in band or a small singular value.
Compare with a passing point in sector 11 near angle -1.60 and require the
sector 14 tangent control to fail at -0.5401 while Hermite passes.
Stop if no step passes, the band is occupied at the root, or after five new
points. This is a local test only. No change to the matching radius.

After the first correction pilot, before the five accepted points, choose
arc lengths of 0.0125 so the first and third targets coincide with the two
earlier failed targets. Expect each correction below 0.003 and both bands
clear at each accepted point. Compare the original guesses on the same contour.
