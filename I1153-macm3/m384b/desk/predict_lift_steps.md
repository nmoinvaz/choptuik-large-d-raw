# desk/predict_lift_steps: which step of the lift makes the centre block jump (#1153, t5 06:20 UTC; written 2026-12-10 06:18 UTC, before any run)

Tool: hp/i1153/jac_diag.py --blocks_only (residual only), 2 threads, nice 10, A 1.45e-3, on the state as stored. Seed = desk/build_seed_rn.py: exact resample of z, h and hp resampled by zero-padded FFT, nothing else changed, in particular nodes and segs are the source's (so "the segs replanned as the lift does" does not occur in the lift: the lift keeps the M 320 plan; a replan is jac_diag --replan_all or pilot --replan). I order t5's steps by what the code does:
- S1 source on its own solver. Known at 3.016: centre 7.7e-21.
- S2 identity: build_seed_rn.py source -> M_NEW 320 (same resample call, same h/hp FFT at 320). Expect the source's bits or 1e-20.
- S3 the seed at 384 with the source's plan (the seed as made). Known at 3.016: centre 2.58, 3.018: 1.1e-3, 3.020: 7.1e-5.
- S4 as S3 with every segment replanned at M 384 (jac_diag --replan_all, which reports F on the stored and on the new plan).
- S5 S1 to S3 at 3.028 (centre 4e-5 in its seed).

Outcomes and meaning.
- S2 centre jumps: the resample call or the h/hp FFT is the cause. I put this at 5 percent (the round trip 320 -> 384 -> 320 of h and hp is 1e-18 and the z resample is integer arithmetic).
- S2 clean (below 1e-18) and S3 jumps: the change of M is the cause, not the code: the M 320 collocation solution has an alias error that its own grid does not see, and the exact resample onto 384 points evaluates the equations without the alias. Such an error needs content at k above M/4 in the quadratic terms: p1 reaches 0.05 at k 301 at 3.020, and it grows as D falls, as the centre residual does. I put this at 70 percent. Then S4 gives the same centre as S3 within a factor 2 (the centre block does not use the plan, only the outer blocks do).
- S4 centre differs from S3 by more than a factor 10: the plan is the cause (20 percent for "the plan enters the centre block", though by construction the centre block is not integrated along segments). I expect the same centre to 3 digits.
- S1 to S3 at 3.028: S3 centre about 4e-5 (known), S2 clean, S1 clean.
Total |F| and worst block index are tabulated per step; S2 worst block at the round-off level.
Cap: stop at 45 minutes (from 2026-12-10 06:18 UTC): by 07:05 UTC, whatever is done.
