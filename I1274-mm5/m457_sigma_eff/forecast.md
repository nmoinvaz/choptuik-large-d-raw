# forecast, written 2026-12-17 12:45 UTC before any evaluation of F on a perturbed state

| quantity | forecast | range |
|---|---|---|
| z_base \|F\| (4 threads) | 2.745e-28 | 2.6e-28..2.9e-28; P(3 digits equal) 0.8 |
| seconds per evaluation (4 threads, beside m455's 10) | 60 | 35..120 |
| all evaluations done | ~13:10 UTC | 13:00..13:40 |
| \|F(z+w_late)\| | 3e-4 | 1e-6..1e-1 |
| \|F(z+1000 w_late)\| / \|F(z+w_late)\| | ~1000 | control passes (above 100) with P 0.9 |
| \|F(z+s)\| | 2e-6 | 1e-9..1e-3 (s is the family's tangent: F changes by dF/dD x dD x 2.6e-3) |
| \|F(z+w_early)\| | 7e-5 | 3e-7..3e-2 |
| sigma_eff(w_early) / sigma_eff(w_late) | 1 | within 3x with P 0.7 |
| band of w_late (primary) | high | P(high) 0.85, middle 0.12, low 0.03 |
| \|F(z+w_late_nop1)\| (\|w\|max 5.9e-6) | 1e-6 | 1e-12..1e-3 |
| band of w_late_nop1 | high P 0.65 | middle 0.30, low 0.05 |
| verdict from the primary reading alone | candidate 8 | |

## Forecast of the ladder, written 12:54:17 UTC (after the first set was read; z_wlate_e1 had ended 12:54:00 and its |F| was not read yet)

Scored first set (the table above was written before any evaluation; misses stay in it):

| quantity | forecast | read |
|---|---|---|
| z_base \|F\| | 2.745e-28 | 2.745e-28 |
| seconds per evaluation | 60 | 43..44 |
| \|F(z+w_late)\| | 3e-4 (1e-6..1e-1) | 8.152e-06 |
| control ratio | ~1000 | 2.55e+06 (passes; far above linear) |
| \|F(z+s)\| | 2e-6 (1e-9..1e-3) | 1.303e-03 (MISS, above the range) |
| \|F(z+w_early)\| | 7e-5 (3e-7..3e-2) | 1.859e-06 |
| sigma_eff early / late | 1 (within 3x, P 0.7) | 0.90 (full w), 0.81 (no p1): within 3x |
| band of w_late (primary) | high, P 0.85 | middle (5.35e-4), MISS; within 4x of the edge |
| \|F(z+w_late_nop1)\| | 1e-6 (1e-12..1e-3) | 8.152e-06 (same 4 digits as the full w) |
| band of w_late_nop1 | high P 0.65 | high (sigma_eff 1.39) |
| all evaluations done | 13:10 (13:00..13:40) | 12:53:15 |

Ladder (w late without p1, |w|max 5.88e-6; F(z+w) 8.152e-6 at e = 1): two shapes.
- Quadratic, F = 8.15e-6 e^2: |F| at e = 0.1, 0.01, 0.001, 1e-4 is 8e-8, 8e-10, 8e-12, 8e-14. P 0.60.
- Linear, F = 8.15e-6 e: 8e-7, 8e-8, 8e-9, 8e-10. P 0.25.
- Neither (mixed, or a cubic/other power): P 0.15.
Full w follows the no-p1 values within 10% at every e. Ladder takes 8 evaluations, ~6 min, ending ~12:59.

Ladder scored (read 12:59:40; |F| of w late without p1 = 8.152e-06 e at e = 1, 0.1, 0.01, 0.001, 1e-4, full w identical to four digits):

| shape | forecast P | read |
|---|---|---|
| quadratic F = 8.15e-6 e^2 | 0.60 | MISS |
| linear F = 8.15e-6 e (8e-7, 8e-8, 8e-9, 8e-10) | 0.25 | HIT, to four digits at every e |
| other | 0.15 | no |
| full w within 10% of the no-p1 \|F\| at every e | stated | HIT (identical) |
| ladder time | 6 min | 5 min 40 s (12:53:17 to 12:59:40) |

The three misses to carry to the closing report: sigma_eff band of the full w (forecast high, read middle), |F(z+s)| (above its range), the ladder's shape.
