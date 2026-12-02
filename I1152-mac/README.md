# I1152-mac: probes for what is critical below the sonic closing, 3 < D < D* (#1152)

Machine: the Mac (Apple Silicon, macOS), at most 2 processes at nice 10. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1152. The note is notes/LOW_D_BELOW.md of choptuik-large-d (branch
`wip/i1152-below`), run against main at bb86e193 (`solver/matter/ell_collapse.py` last changed in 84e6b2c9). Python
3.14.7: `/Users/nathan/venv-314` (numpy 2.5.4, sympy 1.14.0) for probes 1 and 3, `/Users/nathan/venv-i1021nb`
(numpy 2.5.4, numba 0.68.1) for probe 2.

| file | made by (from `probes/`) | result |
|---|---|---|
| bland_vs_ours.csv, series_3p02.csv | `p1_bland_vs_ours.py REPO SERIES_DIR ..` (log `p1.log`) | Bland's Table 4.4 against ours; our Δ(D) series at D₀ 3.0475 summed to 3.02 (2.2033449, M 512, k ≤ 8); control at 3.04315 PASS (7.2×10⁻¹³ from Newton), exit 0 |
| probes/p1_mutate.log | `p1_bland_vs_ours.py ... --mutate` | Δ₃ × 1.001: control FAILS, exit 1 |
| probes/p2_selftest.log | `p2_evolve_l0.py MATTER selftest` | planted Δ 3.4454 and 2.4849 recovered to 2.5×10⁻⁴; ×1.1 controls miss; exit 0 |
| probes/p2_D4.*, probes/p2_D3.05.* | `p2_evolve_l0.py MATTER 2 p2_D4`, `... 1.05 p2_D3.05` | bisection to 10⁻¹² and the central field of the last subcritical run (`_central_sub.npy`: t, χ(0), max μ); 334 s and 438 s |
| probes/p2_*_run1_* | the same, first run | stopped at the first status 2 (counted since as collapse, as `ell_bisect.py` does) |
| p2_controls.csv | `p2_table.py ../p2_controls.csv REPO p2_D4 p2_D3.05` (log `p2_table.log`) | every triple of extrema; mean of triples 2–3: 3.3740 at D 4 (true 3.4455), 2.4575 at D 3.05 (true 2.4849) |
| probes/p3_gauge.log, p3_gauge_mut_cross.log, p3_gauge_mut_wave.log | `p3_gauge.py`, `--mutate=cross`, `--mutate=wave` | hp's gauge is polar-areal, x = c is an ingoing null direction, the p equation is transport along a nonvanishing field; the D = 3 CSS free wave has a square-root branch at the light cone in x. Exit 0; both controls exit 1 |
| lit/read_log.md | | sources read, with URLs, sizes and SHA-256 |

REPO is a checkout of choptuik-large-d; MATTER its `solver/matter`; SERIES_DIR holds `series_D3.0475_M512_N12.npz`
(`I1067-dh610/`), `series_D3.0475_M384p_N12.npz` and `series_D3.0475_M320_N12.npz` (`I1014-dh170/`), copied by
`git show`. Times in `probes/p2_times.txt` are UTC.
