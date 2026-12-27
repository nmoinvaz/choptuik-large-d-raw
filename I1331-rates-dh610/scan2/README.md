# I1331-rates-dh610/scan2: real-axis scans and the follow in D of solution 2's modes, 26-27 Dec 2026

Machine dh610-fedora. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1331 (part a). Branch `wip/i1331-s2-rates`.

**Withdrawn: every log, scan and vector made on the unpolished states.** The states `n<D>_M<M>.rts` come from `series_to_rt.py`
and have max|F| of 1e-9 to 1e-10 (`polish.csv`, columns before and after). The scans `scan/d12*.log`, `d13.9241.log`,
`d16.2684.log`, the Beyn logs `logs/a_*`, `z_*`, `r_*` made on them (the zero at rate 0.2468, the roots near 0.125 and 0.077
at D 12, the lists at D 13.9241 and 16.2684) are kept as records of what was run and must not be quoted. Their rows are in
`scripts/withdrawn_unpolished_rows.csv`. The polished states are `q<D>_M<M>.rts` and `s2_d12_M32.rts`, `s2_d12_M48.rts`;
results from them are in the code repository's `solver/rt/data/rt_modes.csv`.

- `states/`: the unpolished `n*` and the polished `q*`, `s2_d12_*` states.
- `scan/`: scans and Muller logs (`d12_pol_low_m32.log` is the polished one).
- `logs/`, `bey/`: logs, Beyn columns and vectors (`fm*`, `fn*` and `r_f*` are the follow in D on polished states).
- `scripts/`: shell and Python drivers, `forecast.md`, `REPORT.md`, `polish.csv`.

Added 27 Dec after 04:00: `follow_all.py` and `follow_all_results.csv` (the three modes at M 32 up to D 18.058, one script), the polished
states `q14.9287_M32`, `q16.2684_M32`, `q18.058_M32` and `q14.9287_M48`, `scan/d18.058_pol_m32.log` (real axis, plan flag NOT SETTLED),
`logs/pair_18.058.out` and `logs/z472_18.058.out` (ellipses at D 18.058), and `scripts/dropped_unconverged_rows.csv` (rows left out of the table).
`states/q14.9287_M48_p1.rts` is the first, unsolved M 48 polish; `q14.9287_M48.rts` is the second (max|F| 2.7e-22).
