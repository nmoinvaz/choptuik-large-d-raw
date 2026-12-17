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

## Restart with --lam0 4.655 (t5 m443), written before the second start

**Second start 2026-12-17 06:13:42 UTC (clock).**

**Why.** The first start (06:10:50 UTC, guess 4.558807 from `lam_guess`) was stopped at 06:13:14 UTC, 144 s in, still inside the polish, by killing its own pids (python 30724 and its child 28800; the wrapper then wrote `full.exit`). Its logs are in `aborted_guess/`. Reason, from t5: Lagrange interpolation of `gamma_all.csv`'s stored γ (tilted D 3.02 to 3.044375, highM 3.15 to 3.4) to D 3.125 gives lam 4.6221 to 4.6939 in D and 4.6537 to 4.6561 in sqrt(D−3) over six node sets, all above the old bracket's top 4.5988, so the run would almost surely have ended at the ±4e-2 limit after hours. At lam0 4.655 the ±4e-2 bracket (4.615 to 4.695) holds every interpolant.

**Change.** `full256b.ps1` is `full256.ps1` with `--lam0=4.655` added and the output directory D:/i1070-runs/full_m256b; every other flag and stop rule is unchanged (cap 6 h from the second start; the ±4e-2 stop is now about lam0 4.655, read from the log's "guess lam" line). The rest of this README's first section stands, except the forecast.

**Forecast, registered before the second start (supersedes the table above):**

| Quantity | Forecast | Basis |
|---|---|---|
| lam | 4.6550 (range 4.62 to 4.69) | t5's interpolants; the sqrt(D−3) ones agree to 2e-3 |
| γ = 1/lam | 0.21482 (range 0.2132 to 0.2165) | |
| n_det | 17 (9 to 22) | 3 at the first width, 2 more per widening (7 if the root is within 1e-2 of 4.655, 9 if within 4e-2), then 8 to 11 for brentq at xtol 1e-11 |
| wall | 5.1 h (about 470 s + n_det x 1050 s; 2.7 to 6.4 h) | pilot: 1053 s per determinant |
| peak working set / commit | 11.5 GB / 19.5 GB | pilot |

The chance of reaching the 6 h cap before the root converges is about 30%; the chance the root is outside ±4e-2 of 4.655 is about 5%.

## Third start with cap 9 h (t5 m444), started 2026-12-17 06:15:21 UTC (clock)

**Why.** The 6 h cap carried a chance of about 30% of losing the run before the root converged (forecast above). t5 ordered the cap raised to 9 h. The cap is a constant inside the running wrapper (`-gt 21600`), not a file or a separate process, so it could not be extended in place. No determinant had printed (61 s into the second start, in load and plan), so the second start (06:13:42 UTC, `--lam0 4.655`, cap 6 h) was stopped at 06:15:06 UTC by its own pids (launcher 30592, child 26112; D 100000 untouched) and its logs are in `aborted_cap6h/`.

**Change.** `full256c.ps1` is `full256b.ps1` with the cap `-gt 32400` (9 h) and the output directory D:/i1070-runs/full_m256c. `--lam0=4.655`, every other flag and every other stop rule are unchanged. The forecast of the second start stands (lam 4.6550, γ 0.21482, 17 determinants, 5.1 h wall); the 9 h cap leaves a chance of about 3% of reaching it.

## Result of the third start (ran 06:15:21 to 08:34:15 UTC; written from the clock at 09:03 UTC)

The run ended by itself (`exit=0`, `full.exit`) with its record line in `D3.125_M256.jsonl`. `accept_1070.py` on it: see `accept_result.txt`.

| Quantity | Value |
|---|---|
| lam | 4.655043450730611 (forecast 4.6550) |
| γ = 1/lam | 0.21482076603238787 (forecast 0.21482) |
| n_signchanges | 1 |
| F after the polish | 9.419492246404644e-29 (the polish gave up at its first step: no decrease along the Newton step) |
| determinants | 8 (forecast 17, range 9 to 22) |
| wall | 8334 s = 2.31 h; the record's `seconds` 8318.7 (forecast 5.1 h) |
| per determinant | 956 to 1003 s, mean 974 s |
| CPU | 108554 s |
| peak working set / commit | 11.5 GB / 19.44 GB (forecast 11.5 / 19.5) |
| change from D 3.15, M 160 (γ 0.22738714719098427) | −0.012566381158596 (ratio 0.94474) |

The bracket: signs −1, −1, +1 at lam0 − 1e-4, lam0, lam0 + 1e-4, so the root is in (4.6550, 4.6551), 3.9e-5 above the guess. brentq then took five more determinants; the last two, 4.655043450731 (−1) and 4.655043450736 (+1), are 5e-12 apart, inside xtol 1e-11. ln|det| is about 6930 near the guess and falls to 6908 and 6912 at the root's end.

**Against the forecast:** lam and γ landed on the forecast to 5 digits (the guess was 4.655). The determinant count was below its range: the root sits within 1e-4 of lam0, so the widening stopped at the first width (3 determinants plus 5 for brentq, where I had assumed 7 to 11 for brentq). The wall was therefore 2.3 h, not 5.1 h. The 9 h cap and the ±4e-2 limit were not reached.

**Not measured here:** no M 160 or M 192 solve at D 3.125, so the resolution change of γ at this D is unknown; the −0.01257 above is a change in D (3.15 to 3.125) at different M (160 to 256), not a change of resolution. The stored γ(3.15) at M 128 is 0.2273872422.
