# I361-second-nk-dh370: forecasts and runs of nk_second.py on the second solution's centre, round 2

Machine dh370-fedora, issue https://github.com/nmoinvaz/choptuik-large-d/issues/361, branch wip/i361-second-review (note proof/A_all_second_nk.md).

- `fc_*.log`: second_forecast_361.py runs (fc*.sh the wrappers). Tags x, y, z are rho 1/36 or 1/48 forecasts; l36, l40, l44 are block (60,31,30) forecasts.
- `ver_s1.log`, `ver_c2.log`: real nk_second verifies at rho 1/48, blocks (30,21,20) and (90,31,30). `cen_*.log` are their centre steps.
- `rnd_*_60_31_30.log`: real verifies at block (60,31,30), rho 1/36, 1/40, 1/44; the block class minus the forecast's leave is the rounding term.
- `split_*.log`, `split_err.py`: the two terms of block_part's rounding at block (30,21,20), rho 1/36 and 1/48.
