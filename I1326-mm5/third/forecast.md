# Forecasts (times UTC, 2026-12-23)

## Slopes (four runs, started 09:00, written 09:02 before any result)
- End 09:10 to 09:20. The two radii give Delta_1 equal to 1e-6 for each zero; Delta_1 between 14 and 20
  (the second zero's M = 7 value is 17.046).

## Kernel build (venv-1326t, started 09:00)
- End 09:30 to 09:50, under load 25.

## Control: the second solution through `inputs --zero=` (written 09:02, before the run)
- Passes: Delta(1291) = 1.509092157644954039179862846 within 1e-20, full residual at most 1e-48, the held Delta more
  than 1e-20 off. ks gate 1954 (stored run) or a larger ks. Wall time 0.7 to 1.5 h on 4 to 8 threads.

## Slopes, first try (scored 09:07)
- FAIL: run ended 09:06, but Delta_1 differs between R 0.10 and 0.12 (Z1 -1.65 / 21.96, Z2 29.77 / 160.7).

## Full Newton steps at Z1, Z2, R 0.10 and 0.09 (written 09:10, before any result)
- Each run stops at its floor within 4 evaluations of 4 to 6 min: end 09:25 to 09:40.
- g_max falls below 1e-32 by the second evaluation; the p moves by less than 1e-18.
- Then the slopes: Delta_1 equal at the two radii to 1e-6.

## Full Newton steps (scored 09:25)
- Ended 09:24:42 to 09:25:35 (forecast 09:25 to 09:40). g_max 1e-40 to 7e-47 by the second evaluation; step from p_out at most 7e-19. Hit.
- The two radii give the same zero: Z1 to 7.3e-34, Z2 to 7.1e-35.

## Slopes at the tuned points (written 09:26, before any result)
- End 09:32 to 09:45. Delta_1 at R 0.10 and 0.09 equal to 1e-6, g_max <= 1e-32.

## Slopes at the tuned points (scored 09:31)
- Ended by 09:31. g_max 1.9e-46 to 3.2e-40. Delta_1 at R 0.09 and 0.10: Z1 equal to 4.4e-14, Z2 to 1.3e-13. Hit.

## Delta(1291) for Z1 and Z2 (written 09:33, before any form-S solve; run/forecast_delta.py, forecast_delta.json)
- Z1: Delta_1 = 21.9459484350944, Delta in [1.400107, 1.403585].
- Z2: Delta_1 = 26.5318031244253, Delta in [1.313756, 1.318128].
- The range is w/w_inf from the M = 7 value to 0.3 of the M 5 to 7 shift back. The 1/n^2 term is not in it: the second solution's was -1.55e-4 (series w). The second solution's solved Delta lies inside its range by the same rule.
