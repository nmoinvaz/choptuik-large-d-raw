# forecasts (written before each run longer than 10 minutes)
## 2026-12-24 00:07 UTC: label flow M = 3, u* = 0.00855, z1 = 1e-4 (j1_labelflow_M3_rev.py flow, box 1e-9, tube x5781)
Why: B7_M3 uses the flow from z_s = 5.04e-4 only; the Groenwall tail eps_L(5.04e-4) = 0.1005 is left out of R~, ||(I+R~)^-1||, l~ and rho_R.
eps_L(1e-4) = 0.0197 (eps command, 3 s). Forecast: time 15 to 35 min (J1's z1 = 5.04e-4 took 675 s; U range x5, piece_far 0.05).
Result forecast: flow-only ||R~|| 0.60 (0.5 to 0.7), k-frame + rows flow part 0.78 (0.74 to 0.85); with the tail (0.0197) rho_+ about 0.84 (0.80 to 0.90),
so the degree test closes with margin 1 - rho_+ about 0.16 and ln n0 moves up by about 0.4 (0.2 to 0.8).
## 2026-12-24 00:08 UTC: b7_M3.py box --M=3 (rerun of the stored record), then adjoint (75 s)
Forecast: box 8 min (their number), steps [955, 552, 72] as A(3), state radius 2.6e-6; adjoint 295 steps, chi equal to the stored record to 1e-9 relative on balls (same code, same machine class).
## 2026-12-24 00:12 UTC: j1_h2_second.py chain --lnn=100 --targets=0.0033,0.0048,0.00855 --Zb5=0.0026 (step 4)
Forecast: 5 to 20 min; the three paths agree with j1_close_M3_path / b7_M3_path_far rows: E_vol within 0.05, sum x_Phi within 5 % (J1_h2_M3_second 5: 3.5 %), at 0.00855 about 7.5e9 to 8.3e9;
closes with 3 targets at ln n = 100 (their pad 1e-12 chain: 3 targets with the last bridge of 0 length).
## scoring (2026-12-24 00:37 UTC)
- label flow z1 = 1e-4: forecast 15 to 35 min: wrong (see below).
- box rerun: forecast 8 min, got 641 s (10.7 min, shared cores); steps [955,552,72], state radius 2.61e-6 as forecast; adjoint 107 s (their 75 s); chi equal bit for bit to the stored record: as forecast.
- second H2 on the u* chain: forecast 5 to 20 min, took about 5 min. E_vol within 0.05: as forecast (0.05). sum x_Phi within 5 %: MISS, 8 to 9 % below the first. x_F(u*) 7.5e9 to 8.3e9 forecast for the sum: got 7.30e9, 3 % below the range. Closes with 3 targets: MISS, 2 targets (the bridge from 0.0048 reaches u*).
- label flow z1 = 1e-4 (done 01:29 UTC, 5091 s): time MISS (85 min against 15 to 35). Results against the forecast: flow-only ||R~|| 0.6158 (0.50 to 0.70: in range); k-frame + row flow part 0.809 (0.74 to 0.85: in range);
  with the tail rho_+ = 0.867 (0.80 to 0.90: in range); degree margin 0.133 (forecast about 0.16: close); ln n0 103.15, i.e. +0.65 over 102.5 (0.2 to 0.8: in range). p4: observed label change 0.0251 against the bound 0.0824 (not forecast).
