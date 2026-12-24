# forecast, written 2026-12-23 23:40 UTC before any run
kappa_R~ 1.0001 (1.00003..1.001); kappa_E 1.001 (1..1.1); kappa_l~ 1.001 (1..1.1); largest b passing 2e-9..1e-8; first failure: complex lip (item 2) or Y_N ball radii (item 4); time tube 5-15 min, flow 11 min, paths 30-60 min; ln n0 128.4 (+0.1 at most).

## scored 2026-12-24 00:50 UTC
- kappa_R~ forecast 1.0001 (1.00003..1.001): got 1.0000027 (inv), 1.0000043 (norm), 1.0000133 (rho_R) at b = 1.5e-9; 1.0000040..1.0000201 at 2e-9: BELOW the range.
- kappa_E 1.001 (1..1.1): 1.0000010 (1.5e-9), 1.0000015 (2e-9): in range. kappa_l 1.001 (1..1.1): 1.0000011, 1.0000018: in range.
- largest b 2e-9..1e-8: 5e-7 passes every step (gate flips between 5.2e-7 and 5.4e-7): MISS, 50x above.
- first failure: complex lip or Y_N radii: Y_N radii (lemma S's plain complex box run): right.
- time: tube 5-15 min: 36 s; flow 11 min: 11.6 min; paths 30-60 min: 5 min on 2 processes: MISS (low).
- ln n0 128.4 (+0.1): 128.4 at b <= 2e-9, 128.45 at 5e-7.
