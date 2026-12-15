# I1153-dh610/nh/h22/D3.0145p: 3.01475f's residual on another chart and plan

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. t5's plan candidate (hc 15 Dec 2026), a test of it.
plan_test_b3.py own | new | coarse: the residual of 3.01475f's converged state (|F| 2.68e-11) on its own chart and plan, on the chart and plan of D 3.0145f's start (valley 2819 -> 3136 steps),
and on that plan with every other valley point dropped (the control). One thread, nice 19. Script run_h22_s3o_plantest.sh. Forecast and scoring desk_h22.md.

Second round (00:38 UTC 15 Dec, unit i1153h22r, run_h22_s3q_plandrop.sh, plan_test_b4.py): modes drop:K keep every K-th point of the valley plan. drop:1 equals new bit for bit; drop:3 (1099 steps) 2.0645365199564e-5; drop:8 (412 steps) NaN. hold_noise_m384_loo.out: leave-one-out of the held harmonics at M 384 (hold_noise_b4.py --m384).
