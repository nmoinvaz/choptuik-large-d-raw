Predictions for the 11 stage entries (planted_kK plants K19-22, real K20-22, recomplete K19-22), written 2026-12-05 11:38 UTC before any of them runs.
Basis: data/float64_audit_stages.json (every entry has fits [] from the runs of I1191-dh370/k6) and the call sites of those runs.

Float64 fit calls: none of the 11 makes one (0 of 11; np.polyfit, lstsq, solve and lu_solve are routed to la since #1159, the registry's fits are empty).
Their calls are:
- plants K19 (all 51 plant records dropped, pfull): 552 scipy.optimize.minimize calls at entire_cert.py:179 (a tolerance site, no err); plants K20, K21, K22: 36, 39, 42 of the same
- real K20, K21, K22: 36, 39, 42 of the same
- recomplete K19-22: 22 audited np.sqrt calls at planted_post.py:78 each (84 calls of the site, 22 audited), err at the rounding level (1e-16)
Each run's calls equal the registry's (552/36/39/42, 36/39/42, 22 x 4).

Rows: no row's verdict moves (all stay OK); err and cond move only where a row's own err is below the new np.sqrt rounding err (about 1e-16) or is 0:
the rows that read these producers and are now "audited, no float64 call" may become "audited" with err about 1e-16 and a margin above 1e6; no err above 1e-15 appears.
Coverage: the 740 rows that list these stages become complete when the stage list is their only gap (the number is simulated below from the builder with the 11 entries removed from the registry).
