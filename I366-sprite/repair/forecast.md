# Forecast (2026-12-22 23:09 UTC)
- Run A: b5_flow.py defaults (node 0.5 / nodearc 0.01) at Z' = 0.0020936: about 5-6 min (old record 293 s plus the Jacobian check 10 s and B5' run), sum x_Phi/u* = 9620 +- 30 (review: +0.44 % on 9579.66).
- Run B: --node=0.1 --nodearc=0.002: 15-30 min; sum = 8606 +- 60 (review: 8568.5 before the repair, x1.0044).
- ln C_E: A about 71.865; B about 71.75. B7 degree test threshold ln n about 84.693 (A), 84.58 (B). Grid 0.05: A ends 84.75 (grid 0.25 gave 84.75; 0.05 grid 84.70), B 84.60.

# Score (2026-12-22, from the logs)
- Run A (0.5/0.01): 139 s, sum 9616.29 (forecast 5-6 min, 9620 +- 30): sum right, time better than forecast (the old run's 293 s was on a loaded machine). ln C_E = 71.8681 (forecast 71.865), 0.25 grid n0 84.75, 0.05 grid 84.70 (forecast 84.70).
- Run B (0.1/0.002): 499 s = 8.3 min (forecast 15-30 min: too slow a guess), sum 8605.13 (forecast 8606 +- 60), ln C_E 71.7570 (forecast 71.75), 0.05 grid n0 84.60 (forecast 84.60), 0.25 grid 84.75.
- b5_flow_check.py on B: chain 8374.99, exact flow 5535.70 (review: 8374.9 and 5535.7 with the new data): both below 8605.13.
