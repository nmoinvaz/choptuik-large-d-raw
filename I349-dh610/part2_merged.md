### Results

| id | command | from | exit | files | number printed vs quoted | wall | verdict |
|---|---|---|---|---|---|---|---|
| plot_delta | `cd solver/data && python3 ../plot_delta.py --raw ../../../choptuik-large-d-raw` | solver/data | 0 | all exist | none quoted | 1 s | OK; the regenerated file differs from the committed one: solver/delta.svg |
| plot_echo | `hp/plot_echo.py` | hp | 2 | all exist | none quoted | 1 s | FAIL: exit 2. Adapted `python3 plot_echo.py ../../choptuik-large-d-raw` from hp/: exit 0, OK |
| formula_all | `solver/formula_all.py` | solver/data | 1 | all exist | D = 4: 0/2 MISMATCH | 1 s | FAIL: exit 1; D = 4: not printed: 3.4454524 (nearest printed 2, 0 digits agree); 0.3739610 (nearest printed 0.500000, 0 digits agree). Adapted `python3 ../formula_all.py` from solver/data/: exit 0, OK (one-line patch in a scratch copy) |
| rational_fit | `solver/rational_fit.py` | solver | 1 | none named | none quoted | 2 s | FAIL: exit 1. Adapted `python3 ../rational_fit.py` from solver/data/: exit 0, OK |
| formula_cut_fit | `hp/formula_cut_fit.py` | . | 0 | all exist | limit: 1/1 | 35 s | OK |
| formula_cut | `hp/formula_cut.py` | hp | 1 | none named | none quoted | 22 s | FAIL: exit 1 |
| gamma_dd | `hp/gamma_dd.py` | . | 1 | all exist | none quoted | 2 s | FAIL: exit 1 (existing build) |
| gamma_m48_gap | `hp/gamma_m48_gap.py` | . | 1 | none named | none quoted | 1 s | FAIL: exit 1 (existing build) |
| gamma_compare | `cd hp && python3 gamma_compare.py data/gamma_dd.jsonl data/local/gamma_dd.jsonl` | hp | 0 | all exist | lambda-2 by powers: 5/6 MISMATCH; lambda a1: 1/1; gamma a1 = lambda a1 / 4 (derived): 1/1; lambda a2 (not printed by this script): not checked | 2 s | FAIL: lambda-2 by powers: not printed: 2.2×10⁻⁶ (nearest printed 0.0000021, 1 digits agree) (existing build) |
| plot_extrapolation | `solver/plot_extrapolation.py` | solver | 1 | all exist | none quoted | 2 s | FAIL: exit 1. Adapted `python3 ../plot_extrapolation.py` from solver/data/: exit 0, OK |
| lowD_max | `cd hp && python3 lowD_max.py` | hp | 0 | all exist | maximum: 2/2 | 1 s | OK |
| export_lowD | `hp/export_lowD.py` | . | 0 | none named | none quoted | 1 s | OK |
| export_dd | `hp/export_dd.py` | . | 0 | none named | none quoted | 1 s | OK |
| plot_lowD_values | `hp/plot_lowD_values.py` | . | 0 | all exist | none quoted | 1 s | OK |
| lowD_formula | `hp/lowD_formula.py` | hp | 1 | none named | delta poly: 0/9 MISMATCH; gamma poly: 0/7 MISMATCH | 1 s | FAIL: exit 1; delta poly: not printed: 1.752403 (nearest printed 2, 0 digits agree); 2.486429 (nearest printed 2, 1 digits agree); 8.257623 (neare.... Adapted `python3 lowD_formula.py ../ecc` from hp/: NOT RUN |
| plot_lowD_limits | `hp/plot_lowD_limits.py` | . | 0 | all exist | none quoted | 1 s | OK; the regenerated file differs from the committed one: hp/lowD_limits.svg |
| plot_lowD_logslope | `hp/plot_lowD_logslope.py` | . | 0 | all exist | none quoted | 1 s | OK; the regenerated file differs from the committed one: hp/lowD_logslope.svg |
| lowD_logslope | `hp/lowD_logslope.py` | . | 0 | none named | prediction: 2/2 | 1 s | OK |
| export_delta_all | `cd hp && python3 export_delta_all.py ../../choptuik-large-d-raw` | hp | 0 | all exist | none quoted | 4 s | OK; the regenerated file differs from the committed one: hp/data/delta_all.csv |
| export_delta_all_verify | `--verify` | hp | 1 | none named | none quoted | 6 s | FAIL: exit 1 |
| values_table | `cd hp && python3 values_table.py` | hp | 0 | none named | D = 4: 2/2; gamma(70): 1/1; gamma(100): 1/1; gamma(1000): 1/1 | 1 s | OK |
| track_c | `hp/track_c.py` | hp | 1 | none named | series: 0/6 MISMATCH; limit: 0/2 MISMATCH | 1 s | FAIL: exit 1; series: not printed: 1.684955205950 (nearest printed 2, 1 digits agree); 8.1×10⁻¹¹ (nearest printed -, 0 digits agree); 1.6781710154.... Adapted `python3 track_c.py real` from hp/: exit 0, OK |
| plot_physics | `solver/plot_physics.py` | . | 0 | all exist | none quoted | 1 s | OK; the regenerated file differs from the committed one: solver/physics.svg |
| modecount_test | `hp/modecount_test.py` | . | 1 | none named | none quoted | 1 s | FAIL: exit 1 (existing build) |
| dd_D5 | `hp/compare/dd_D5.py` | . | 0 | all exist | D = 5: 2/2 | 80 s | OK (existing build) |
| data_all | `solver/data_all.py` | solver | 1 | none named | D = 5 f64: 0/1 MISMATCH | 1 s | FAIL: exit 1; D = 5 f64: not printed: 3.221701945 (nearest printed 2, 0 digits agree). Adapted `python3 ../data_all.py` from solver/data/: exit 0, OK |
| cmp_ecker | `hp/compare/cmp_ecker.py` | hp/compare | 1 | none named | moves: 0/1 MISMATCH; offset: 0/2 MISMATCH | 1 s | FAIL: exit 1; moves: not printed: -1.66×10⁻⁴ (nearest printed -, 0 digits agree); offset: not printed: 2.7×10⁻⁷ (nearest printed -, 0 digits agree.... Adapted `python3 cmp_ecker.py ../ecc` from hp/compare/: NOT RUN |
| identity_check | `I200-mac/identity_check.py` | . | 0 | all exist | none quoted | 2 s | OK |
| eeg20 | `solver/eeg20/` | . | 0 | none named | ratio: 2/2 | 2 s | OK (existing build) |
| tilt | `solver/eeg20/` | . | 0 | none named | measured/predicted at x = 1 (derived): 4/4 | 1 s | OK (existing build) |
| maxc | `solver/eeg20/` | . | 0 | none named | ratio: 2/2 | 2 s | OK (existing build) |

