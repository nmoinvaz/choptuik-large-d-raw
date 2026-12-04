# I1167-mac: pade_twin_peak's peak stage on macOS (arm64), against win2's, for #1167

Machine: the coordinator's Mac (Apple silicon, macOS 27), venv with multidouble 6.7.0's Python package
(`requirements-dd.txt`), python-flint 0.9.0. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1167

- `pade_peak/peak_float64_barrier.txt`: the `peak` stage at main 0e744d5c (barrier in float64), 2026-12-04. P_lo differs
  from win2's by up to 2.0e-4 relative; P_gap's lower end reads 5.4e-5 here, 3.3e-5 on win2.
- `pade_peak/peak.txt`, `peak_plants.json`: the `peak` stage of wip/pade-duals (61639afd, stacked on main d9312649;
  barrier in double-double).
- `pade_peak/compare.out`: `I1167-win2/pade/tools/compare_peak.py new_default/peak_plants.json` against this run, which
  exits 1. 2645 of 2808 floats differ: P_lo by up to 3.1e-4 relative, the gap by a factor of 13, snap_t by a factor of 100.
- `pade_peak2/`: wip/pade-duals f65fdb71 (stacked on main e1579168) on macOS: `fp_mac.txt` (the 18 cases, equal to win2's), `peak.txt`, `peak_plants.json`, and `peak_compare.txt` against `I1167-win2/pade2/new_default`: every float equal but the seconds and one, `/1.01/twins_ctx/chord2/31/P_fine`, 3.2e-16 relative.
- `pade_peak3/`: wip/pade-duals 6f76715d (stacked on main e1579168) on macOS: `peak.txt`, `peak_plants.json`, and `peak_compare.txt` against `I1167-win2/pade3/new_default`: every float equal but the seconds (`pade_peak_compare.py` exit 0).
