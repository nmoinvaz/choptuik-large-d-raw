# Forecast (written 2026-12-22, before the runs; scored below)

Clock at writing: see start.txt (02:16 start).

| run | forecast |
|---|---|
| default 73.89 closure+lip (no option) | record equals stored b8m_lc_K4.log's last line apart from `time`; ~220 s (4 jobs at once, maybe 250 s) |
| 73.89 with --kappa1=0.6/73.89 | same record plus kappa1_spec, kappa1, Z_B; ~220 s |
| 50, 45 with --kappa1=0.6/73.89 | close, ratios <= 0.990, d0 3.586e6, Lipschitz theta 0.7355; ~185-250 s |
| 40, 30, 20 | close, d0 3.586e6 (20: 3.587e6), theta 0.7355 (20: maybe 0.7355-0.736) |
| Lemma J at 73.89, 50, 45, 40, 30 | theta 0.17593; 20: 0.17617; ~60 s each |
| Lemma J control: radius mismatch | exit 1 "record refused" |
| b8m_lc_numcheck.py 1000 at 45 | ALL CHECKS OK (same h as 73.89 apart from digits); it needs the 45 record |
| zb=0.0101 at 45 | fails, ValueError "c lower bound on F", no record, exit 1 (traceback) |

## Scoring (2026-12-22 03:03 UTC)

| run | forecast | result |
|---|---|---|
| default 73.89 | equals stored apart from time; ~220-250 s | equal (record, lip.json, lcj.json, texts); 271 s with four jobs: time forecast low |
| 73.89 with option | same plus radius fields | right; 271 s |
| 50, 45 | close, ratios <= 0.990, d0 3.586e6, theta 0.7355; 185-250 s | right (ratio 0.9901 rounds to 0.990; 270 s: time forecast low) |
| 40, 30, 20 | d0 3.586e6 (20: 3.587e6), theta 0.7355 (20: ~0.736) | right: 20 gives d0 3.5866e6, Lip theta 0.73648 |
| Lemma J | 0.17593; 20: 0.17617; ~60 s each | right on theta (30: 0.1759313); time wrong: 5 s, not 60 s |
| radius mismatch | exit 1 | right |
| numcheck at 45 | ALL CHECKS OK | right (~7 min per run, not forecast) |
| zb=0.0101 at 45 | fails, c lower bound on F, no record | right (exit 1) |
Unforecast: theta0 is not monotone in L0 (5.84e-5 at 45 and 40, 2.33e-3 at 30, 4.46e-4 at 20); h_Sp grows from 6e-7 (73.89) to 3e5 (20).
