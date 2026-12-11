# AC23b-sprite1: Keller-Segel mode counts by the winding of an entire determinant (ks_det.py), profiles 1-3 at D = 3 and profile 2 to D = 9.75

Machine: Fly sprite (Linux x86-64, python-flint, numpy), 2026-12-11 10:57 to 12:33 UTC, code at main f81a61de
with `solver/harmony/brownian/ks_det.py` (new) and a batch hook in `ks_winding.py`, merged into main afterwards.

- `tables/`: the profile tables of `ks_det.py build` (`<profile>_D<D>_xm<xm>.json`; `e` is the explicit profile, `_fine`
  150 bits and N 40, `_X16` the start at X = 16).
- `wind/`: `wind_runs.jsonl` (every winding: rectangle, count, evaluations, finest edge step, real zeros) and
  `wind_table.md` (`summarize.py`).
- `checks/`: the logs of `ks_det.py check` (a, c, d), `nodes`, `supv`, the winding controls (`e_controls.log`,
  `ks_winding_controls.log`), `ks_gauge_nodes.py`, the finite-element and Galerkin cross-checks, and the final regression.
- `extra/`: profile 2 at D = 3.5, 5, 7, 9.75 and profile 3 at D = 4, 6 (`scan_extra.py`, `extra_runs.jsonl`).
- `explicit_poly.py`, `explicit_spectral.py`, `fem_check.py`: the polynomial ansatz for the explicit profile, the Galerkin
  and the finite-element checks (independent of `ks_det.py` but for the profile). `run_*.sh`: the batches.
- `prefix_run/`: outputs of earlier versions of the code (before the segment cut of psi_in's series and with a degree-6
  trend); kept as the evidence of those defects, not results.

Main's `solver/harmony/brownian/data/ks_modes.csv` is `ks_det.py csv wind/wind_runs.jsonl extra/extra_runs.jsonl`.
