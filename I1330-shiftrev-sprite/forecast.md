# Forecast (written 2026-12-26 09:30 UTC, before computing)

Two places where an error is most likely:

1. **The converse (step 4 of the note), not the proposition.** Reason: the proposition is a finite polynomial identity
   that the note's own script checks. The converse is an argument about formal series. For the heat-type
   equation u_s = D^2 u every rate has a formal solution (u_0(t) is free), so the spectrum comes only from
   convergence for |u| < rho. The note says the radius is "not examined". I expect statement 2 to be proved for
   formal series only, and the word "proved" in the verdict to overreach. Also the rate 1 resonance in the gauge
   integral a_0 = -sigma int kappa f dt: for a test rate = -1 (mod i omega) the integral has a ln(-t) unless the
   resonant harmonic vanishes.
2. **The tensor rule at finite l versus l of order D, and the claim "gravitational wave".** Reason: l(l+n-1)/r^2 is
   O(l) after the scaling s = r^2/(2n), not O(1/n), so it is not dropped, and psi = r^l chi works only for
   l << n. Vector and scalar-type perturbations are not covered, yet section 3 of the shift note says "every
   gravitational wave decays".

Other forecasts:
- The limit gives phi_s = D^2 phi and c_s = sigma kappa^2 c with the same sigma (= 1 for R_mn = d_m phi d_n phi
  and phi scaled by sqrt(n)), up to my normalization of phi; terms of order 1/n dropped: a-1, the (2s/n) d_s^2 term
  (a singular perturbation at the light cone) and the (1/n) d_s term.
- Test-field growing rates on solution 2 (own discretization): the pair 0.20697649 +- 1.18738188 i, to 1e-6 or
  better, if the discretization converges; a real -1.. and 0 (or -2) as the shifts.
- The 5 planted faults exit 1.
- Time: the center for solution 2 by conv.py: minutes. Total work about 4 h.
