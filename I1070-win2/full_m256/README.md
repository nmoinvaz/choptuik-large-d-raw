# I1070-win2/full_m256: full solve of γ at D 3.125 at M 256 (hp/lowD_gamma.py)

Machine win2 (Core Ultra 7 265K, 20 threads, 95.5 GB RAM). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1070 (coordinator t5, m442). Written before the start, which was 2026-12-17 06:10:50 UTC (clock). Follows `../pilot_m256/` (raw 6fe947b48).

**Order (quoted):** full `lowD_gamma` solve at D 3.125, M 256, same state and flags as the pilot, `HP_DENSE_M_MAX=256`, 18 threads, BelowNormal, beside the D 100000 job (untouched), timeout 6 h. Stop rules: if the bracket reaches its ±4e-2 limit without a sign change, or the polish gate (|F| < 1e-27) fails, the run stops and I report; no widening of the bracket and no change of the guess without t5's word. At the cap, report the last determinant and lam.

**Input:** `I1231-dh170/inputs/lowDhm_x0.000625-0.95_D3.1250_M256.npz`, blob 9a45d7ae0c44 (checked at the pilot), n = 19457. **Code:** D:/choptuik-large-d at main 02dd559d, venv-i1239. Command, from D:/choptuik-large-d/hp, by `full256.ps1`: `python -u lowD_gamma.py D:/i1070-runs/full_m256/D3.125_M256.jsonl <state> --threads=18 --polish=2 --xtol=1e-11`, no `--lam0` (guess 4.558807 from `lam_guess`).

**One departure of the script from the order, handled by the wrapper:** `find_lam`'s default widths are (1e-4, 1e-3, 1e-2, 4e-2, 1e-1), so after ±4e-2 it would go on to ±1e-1. The wrapper kills the run once both lam0 ± 4e-2 determinants have printed with all signs equal, which is the ±4e-2 limit of the order. The wrapper also stops on F above 1e-27 after the polish, at 6 h, and (my addition, for the D 100000 job) on a working set above 20 GB or commit above 28 GB. `memlog.txt` every 20 s; `full.exit` at the end.

**Forecast, registered before the start:**

| Quantity | Forecast | Basis |
|---|---|---|
| lam | 4.6175 (range 4.56 to 4.64) | extrapolations to D 3.125 of #1070's four rows: quadratic in γ 4.6195, cubic in γ 4.6407, quadratic in lam 4.5837, cubic in lam 4.6175; the script's table guess is 4.5588 |
| γ = 1/lam | 0.21657 (range 0.216 to 0.219) | |
| n_det | 16 (7 to 22) | 3 determinants at the first width, 2 more per widening, then 7 to 11 for brentq at xtol 1e-11; D 3.3 at M 160 needed 18 |
| wall | 4.9 h (about 470 s + n_det x 1050 s; 2.1 to 6.2 h) | pilot: 1053 s per determinant |
| peak working set / commit | 11.5 GB / 19.5 GB | pilot |

Risk the order did not cover: my extrapolations put the root above the guess (4.57 to 4.64), and the ±4e-2 bracket about the guess ends at 4.5988. I put the chance the root lies inside it at about 50%. If it does not, the run stops at the limit by the order's rule and I report. There is also a 20 to 25% chance of reaching the 6 h cap before the root converges.
