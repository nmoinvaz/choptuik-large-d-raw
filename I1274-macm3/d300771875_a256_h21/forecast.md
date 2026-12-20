# Forecast, written before the run (t5, 2026-12-20)

| item | forecast | range | basis |
|---|---|---|---|
| plain check, max abs F | 3e-27 | 5e-28 to 3e-26 | the state's own solve (mm5, F765) |
| stored check | 1.3e-26 | 1e-28 to 1e-14 | W56 M' 256's stored check, 1.317e-26 |
| control | 1e-4 | 1e-5 to 1e-3 | W56 M' 256's control, 1.25e-4 |
| Newton 1, max abs F after | 2e-28 | 1e-29 to 1e-26 | W56 M' 256: 1.317e-26 -> 1.923e-28 |
| lambda | 9.3340 | 9.3320 to 9.3360 | the fits' spread, doubled |
| iterations to tol 1e-15 | 5 | 3 to 6 | W56: 4 from 4.6e-5 away; here about 1e-3 away |
| wall time | 8 h | 6 to 11 h | W52 at M 320 on macm3 took 15.5 h; (256/320)^3 of that is 7.9 h |
| max resident memory | 2.2 GB | 1.5 to 4 GB | W56 M' 256 on dh370: 2.16 GB |
