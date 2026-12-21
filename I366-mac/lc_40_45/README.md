# I366-mac/lc_40_45: the B8 side of the chain in the light-cone gauge between ln n0 = 40 and 45, and four code gaps of the B8 scripts

Machine: Nathan's MacBook Air (Apple M5), macOS 27.0.1. Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366. Branch `wip/i366-lc4045` of the main repository.
Every run is one process under nice 10, one at a time.

## Forecast (written 2026-12-21 18:47 UTC, before any run of the scan)

`forecast.py ../lc_chain` (output `forecast.out`) reads the stored rows at ln n0 = 40, 45 and 50 of `../lc_chain/`.
Its form: delta_Phi of (H8)(ii) is remainder + series + eta (`b8m_h8.py`'s parts). The series and eta parts are
interpolated linearly in ln n0. The remainder part is interpolated log-linearly between 40 and 45,
R(L) = R40 (R45/R40)^((L - 40)/5); its stored rate is d ln R / d ln n0 = -0.200, so R goes like n0^(-1/5). Lemma LC's
theta is extrapolated linearly from 45 and 50, and d0 is the stored 3586305.5 of 45 and 50 (it comes from the bands
N0, Na and L).

| ln n0 | Lemma LC, arc | B8 arc, `--d0=1e7` | delta_Phi (delta_ref 200) | (H8)(ii) |
|---|---|---|---|---|
| 40 | closes, d0 3.586e6, theta 0.0487 | closes (stored) | 358.117 (stored) | fails (stored) |
| 41 | closes, d0 3.586e6, theta 0.0486 | closes | 307.07 | fails |
| 42 | closes, d0 3.586e6, theta 0.0486 | closes | 265.28 | fails |
| 43 | closes, d0 3.586e6, theta 0.0485 | closes | 231.07 | fails |
| 44 | closes, d0 3.586e6, theta 0.0484 | closes | 203.06 | fails |

So the forecast is that the B8 side holds first at the integer ln n0 = 45, as now; by this form delta_Phi crosses 200
at ln n0 = 44.12. Scoring: each cell is a hit if the verdict matches; a delta_Phi is a hit if it is within 1% of the
run's value, and theta within 0.0005.
