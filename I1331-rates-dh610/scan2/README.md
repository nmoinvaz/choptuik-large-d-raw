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
