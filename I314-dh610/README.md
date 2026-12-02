# I314-dh610: the held fits' spread over degree outside their data (scoping of #314's D = infinity anchor)

Machine: dh610 (dh610-fedora, Intel i7-12700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/314

Source: `hp/data/held_fit_d6.json`, `held_fit.json`, `held_fit_d10.json` of choptuik-large-d at 1d2e1a2a (main).
Python 3.14 venv-i1050, numpy 2.5.4. No solver run: the fits' Chebyshev series are evaluated outside their data.

| file | holds |
|---|---|
| `plot_fit_spread.py` | the script: `python3 plot_fit_spread.py <checkout of choptuik-large-d> [--plant=P --expect=E]` |
| `fit_spread.csv` | harmonic, x = 1/(D − 2), D, relative spread over degree, degree-8 amplitude, for x in (0, 0.03] |
| `fit_spread_table.csv` | the same at x = 0 (D = ∞), D 100 and D 200 |
| `fit_spread.svg` | the graph embedded in the issue post |

The spread of harmonic k is sqrt(Σ over cos, sin of (max − min over the three fits)²) / sqrt(a² + b²) of the degree-8
fit, with (a, b) = √n v. It is a spread over fit choices, not an error bar.

Control: `--plant=1e-5 --expect=1e-5` scales the degree-10 fit's harmonic 5 by 1 + 1e-5 and requires its D 100 spread
(1.1e-7 unplanted) to read 1e-5 within 20%: passes, exit 0. `--plant=0 --expect=1e-5` reads 1.105e-7 and exits 1.
