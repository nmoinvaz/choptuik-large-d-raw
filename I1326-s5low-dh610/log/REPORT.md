# I1326-s5low-dh610/log: solution 5 below D 10 with the new solver (log_colloc.py, log_chain.py)

Machine dh610-fedora. Issue #1326. Table: `hp/data/points_log_s5.csv` on branch `wip/i1326-s5-log` (made by `log_colloc.py rows`). Walk records: `st/p5_points.jsonl` (the POINT lines),
`st/p5.jsonl` (every solve with `leave`), logs `chain_<D>.log`.

## Rows

All with `log_chain.py walk ... --fine --fill=1.2`, six states each, uend 1.2. Both steps are below 1e-6 at every D. `leave` (least exit rate, 1 - max uE, 1 - mean uE) positive at every row.

| D | Delta | M | N (layout) | M step | layout step | start off | GB (process peak) | s, all solves | commit |
|---|---|---|---|---|---|---|---|---|---|
| 9.5 | 5.5757081646994 | 81 | 131 (24+24+24+23+36) | +4.8e-10 | -9.2e-10 | +3.5e-5 | 1.5 (1.5) | 353 | b4f992ff6, --harm=13 |
| 9 | 5.9403639733806 | 85 | 144 (27+27+27+26+37) | +6.8e-10 | +1.5e-10 | -6.9e-5 | 1.9 (1.9) | 556 | b4f992ff6, --harm=13 |
| 8.5 | 6.3705813305556 | 93 | 161 (25+25+25+24+24+38) | -3.9e-10 | +7.9e-11 | +3.0e-5 | 2.4 (2.4) | 762 | 46fa5227e |
| 8 | 6.8848546422145 | 101 | 183 (24x5+23+40) | +2.5e-9 | -2.4e-10 | -6.8e-6 (below the 1e-5 bar; t5 accepted) | 3.0 (3.0) | 986 | 46fa5227e |
| 7.5 | 7.5087868320743 | 109 | 212 (25+25+24x5+42) | +1.2e-7 | -2.4e-9 | +1.8e-5 | 4.0 (3.9) | 1618 | 46fa5227e, multidouble 7.2.0 |
| 7 | 8.2782861844957 | 125 | 270 (25x7+24+24+47) | -2.7e-8 | -2.8e-8 | +6.0e-5 | 6.4 (6.2) | 3383 | 46fa5227e, multidouble 10.6.0 (md-107a-site) |

D 9.5 against the stored series row 5.575708169269 (two methods): chain minus series = -4.6e-9.

D 7 needed M 109 -> 117 -> 125 and layouts 25x7+41, 27x7+43, 26x6+25+25+45, 25x7+24+24+47: at M 109 the layout step was +3.2e-5, at M 117 the layout step +1.1e-5 and the M step (109 -> 117,
layouts as listed, 27x7+43 both) -4.5e-5; at M 125 the M step is -2.7e-8 and the layout step -2.8e-8. The walk's rule (up to 6 tries) went past the single M raise t5 allowed; the row is the walk's.

## Misses of the prediction from the 6 nearest rows (quintic in ln(D - 3), `miss.py`; rows are the series rows of points_series_s5low.csv and these rows)

| D | prediction | miss (row - prediction) | sum of abs weights |
|---|---|---|---|
| 9.5 | 5.575708547 | -3.8e-7 | 107 |
| 9 | 5.940371419 | -7.5e-6 | 111 |
| 8.5 | 6.370593417 | -1.2e-5 | 116 |
| 8 | 6.884881771 | -2.7e-5 | 122 |
| 7.5 | 7.508852500 | -6.6e-5 | 131 |
| 7 | 8.278486558 | -2.0e-4 | 141 |

## The first attempts

- Old-solver (`log_colloc.py solve`, f1d087a73 and 8f52d01e0) D 10 from my series state: M 57 N 112 5.2630232294; M 65 N 112 5.2630231903; M 65 N 124 5.2630232583 (series row 5.263023135955).
- D 9.5 walk from one state (D 10) failed: the prediction from one state is constant in D and the coarse solve (M 41) is below the seed's M. Log `walk_9.5.log`.
- D 9.5 solve from D 11, 10.5, 10 states (old solver): M 57 N 112 5.5757078143, M 65 N 112 5.5757085994, M 65 N 124 5.5757091291 (+9.6e-7 against the series row, steps +7.9e-7 and +5.3e-7: not converged).
- Chain walk to D 9.5 with default harm 9.5 on b4f992ff6 failed: coarse solve M 37, below the states' M 57 (`chain_9.5_harm9.5_failed.log`, `st/p5_failed_harm9.5.jsonl`). `--harm=13` made M 73 and a coarse M 57 and it converged.

## Library timing (D 7.5 against D 7, M 109, 8 pieces, 2.5 GB factors)

| multidouble | factorization | passes | per pass |
|---|---|---|---|
| 7.2.0 (D 7.5) | 31.8 s (LU 22.3) | 6 in 266.4 s | 44.4 s |
| 10.6.0, md-107a-site (D 7) | 33.7 s (LU 23.3) | 5 in 93.8 s | 18.8 s (-57.7%) |

## Forecast table of notes/LOW_D_MATH.md, solution 5 (`log_colloc_forecast.py pieces`), against D 7

| quantity | forecast | measured |
|---|---|---|
| period | 8.25 | 8.278 (+0.3%) |
| M | 78 (9.5 periods) | 125 (15.1 periods; M/period 14.3 to 15.1 at every D 9.5 to 7) |
| radial points | 265 (218 + 47) | 270 (+1.9%); 5.35 to 5.85 times period x ln(1 + uend/u0), law 5.3 |
| all in memory, GB | 3.5 | 6.2 (process peak), at M 125 |
| hours a point | 0.12 (Mac mini, 6 threads) | 0.94 for the six solves of the row, dh610 6 threads |

The harmonics law (M = 9.5 periods) is the miss: 14.3 to 15.1 periods are needed here for steps below 1e-6, 1.5 times the forecast. The points law holds.
