# I1207-mac: gamma(D) on the cut formula's variable, and its predictions of gamma at D 3 to 3.3

Machine: t5's Mac (macOS, arm64), python 3.14, python-flint (256 bits).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1207

- `gamma_cut.log`, `gamma_cut.json`: `cd hp && python3 gamma_cut_fit.py --json gamma_cut.json` at choptuik-large-d
  3437997b5 (branch wip/i1207-gamma-cut), data gamma_all.csv at 0ba3e99b (before #1203's runs), 2026-12-05, 64 s.
- Predictions (median of 18 fits, +- half their range, a spread over fit choices): gamma(3.05) 0.163266 +- 4.0e-4,
  gamma(3.1) 0.200477 +- 8.2e-4, gamma(3.2) 0.248606 +- 2.0e-4, gamma(3.3) 0.280712 +- 4.0e-5, gamma(3) 0.07 +- 0.13.
  Posted on #1207 (comment 7441207844) before #1203 reported any gamma on its grid.
- Checks: P1 (plant in class) and P2 (README's rational gamma formula as a plant) recovered within their spreads; P3 (D 3.7
  moved by 20 sigma) fires, max |r|/sigma 5.4.
- A first version imposed gamma(inf) = 1/2 by a point of sigma 1e-40, which made the 256-bit normal matrix singular; the
  constraint now eliminates c_0 exactly.
