# I1128-band-sprite: the two-series join with the horizon band at M 3 and 5, D 30 to 1000 (#1128)

Machine: Fly sprite (x86-64 Linux, 8 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1128

Made by `solver/factored_s/join2_band.py` (sweep and pilot), branch `wip/i1128-band`. Logs `*.log`, one record per point
`*_D<D>_M<M>_xl<x_l>.json`, `pilot_band.json`. The forecast is `forecast.md`.

`review/` holds the fine scan in D at x_l = 1/√2, M = 3 (notes/FACTORED_FORM_S.md section 12.8), made on 2026-12-22 on two Fly sprites. `join2_band.py table review/*.json` makes
`solver/factored_s/join2_band_fine.csv` of the main repository from it. The sprite restarted during the runs g, j and k to n, so their `.out` files for D 201.25, 301.6 and
500.4 to 501.6 were finished by g2, j2 and the later k to n.
