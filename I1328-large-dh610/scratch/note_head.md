# Reiterer–Trubowitz's equations at large D: the solver's lost digits and the cure (#1328)

`rtshoot` (solver/rt/shoot, notes/RT_FORMULATION.md) refused its first Newton step at D 30, 40 and 100, even from a state
that solves the equations to 1e-10.

**Verdict.**

- **What loses the digits.** Two things. (1) The values of ω₄ at the center (`d4(0)`), harmonic by harmonic. A wave
  that comes in is focused there by a factor G, so the rows at the first node see `d4(0)` only through 1/G. At M 32 the
  smallest singular value of the Jacobian is 6e−4 at D 4, 2.6e−18 at D 15.5, 6.5e−31 at D 30 and 2.5e−40 at D 40.
  (2) The quad-double solves rounded the constants made from D, such as 1/(D − 3), to double-double (1e−32). The
  same G multiplies that: `d4(0)` was off by 1.8e−12 at D 40, and Δ by 5.7e−16.
- **What cures it.** Newton without the weak directions (`--cut`): the singular directions below a cut keep the start's
  values, and the cut comes down in stages, each from the solution of the last. A direction of singular value s changes
  no equation by more than s. The constants now have the precision of the solve.
