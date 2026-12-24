# I361-sprite-nf: a second, blind look at the finite-D inner problem with every harmonic (D = 1000)

Machine: choptuik-sprite2 (Fly sprite, 8 vCPUs), 2026-12-24.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: branch wip/i361-finite-second (6cb0952b2), `solver/inner_conv/nk_finite_second*.py`; the note is
`proof/A_all_finite_second.md`. Result: no certificate. The equations agree with the field equations, and a float64
center at D 1000 gives Delta 1.654240854145959.

- `eqs*.log`: the symbolic check of the equations and its two mutations.
- `start*`, `ladder.log`, `lad_M*_J*.npy`: the centers, by harmonics M and powers J.
- `ladder_mut_*.log`, `mut_*.npy`: the same with a wrong equation.
- `est_*.log`: float64 estimates of the contraction numbers (not bounds).
- `old/`: runs of earlier versions of the code, superseded.
- `forecast.md`: what was expected before each run.
