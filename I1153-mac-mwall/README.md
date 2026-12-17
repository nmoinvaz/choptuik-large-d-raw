# I1153-mac-mwall: the M wall of the low-D walk: forms of the M error, forecast of B384, M needed below D 3.009

Machine: mac (the coordinator's Mac, an Apple M5 laptop, macOS), one process at nice 10, no kernel solves. Issue
https://github.com/nmoinvaz/choptuik-large-d/issues/1153.

- `criteria.md`: the forms, fits, scoring and planted-truth protocol, registered before B384's result
  (raw `I1153-dh610/m384/`).
- `forecast.out`, `forecast.json`: each form's Δ(384) − Δ(320) at W56 (D 3.00915625), from
  `cd hp && python3 i1153/m_wall.py forecast --json forecast.json` on the code repository's branch `lowd/i1153-m-wall` at 3c9cc163.

## After the registration, before B384's result (code 270938a0)

Made from 03:00 UTC on, while B384 ran; none of it changes the registered forecast or scoring.

- `planted.out` (exit 0) and `planted_ctl_drop.out`, `planted_ctl_beta.out`, `planted_ctl_kappa.out` (each exit 1):
  P1–P4 of criteria.md and its three controls, `python3 i1153/m_wall.py planted [--mutate=...]`.
- `fit.out`: the real fits and criteria.md's tests, `python3 i1153/m_wall.py fit`. By the registered rule the data
  prefer F2 weakly: rms of ln|c| on the nine 0.0368 against F1's 0.0762 (2.07 times smaller); out of range, F1 fitted
  on the nine misses all 23 changes at D 3.0425–3.2 (0.15 of the measured at 3.0425, 3e-17 at 3.2) and F2 passes 16,
  failing 7 at D ≥ 3.08125 where |c| ≤ 7e-14 (0.14–0.44); at D 3.0425–3.05 F2 gives 0.60–0.64 of the measured.
  Both pass the leave-low-out test. F3's κ over 18 triples is 1.6995–2.1997, F2's 2.0256 inside. The F2b lines
  (A ∝ β^p) are information, not registered.
- `forecast_dd.out`, `forecast_dd.json`: the forecast with each ladder Δ differenced in double-double. F3 moves from
  −7.058e-6 (−4.094e-6 … −8.224e-6) to −7.055e-6 (−4.125e-6 … −8.225e-6); F1 and F2 do not depend on the ladders'
  digits. The registered numbers are `forecast.out`, reproduced by `forecast --registered`.
- `wall.out`, `m_wall_lowD.csv`, `m_wall_lowD.svg`: step 4 from F2 fitted on the nine,
  `python3 i1153/m_wall.py wall --csv ...` and `plot` (copies of `hp/data/m_wall_lowD.csv` and `.svg`).

Corrections to criteria.md's text, found after the push: the dd384 set spans D 3.04315–3.2 (21 changes), not
3.04315–3.15; the code's set, which made the forecast, was the 21.
