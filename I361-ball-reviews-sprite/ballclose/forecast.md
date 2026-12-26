# forecast (written 19:45 UTC 2026-12-25)
- float64 baseline `mode_cut.py logprofile` J 80 (JM 128, nth 1200): ~2.5 min, 1 core; `run` K 400 N 101: ~1 min. Result: lhs 1.570e-3 (the review's), a_dat 2.19e-4.
- (20:15) J 20 end-to-end test (float profile JM 128 nth 128 ~2 min, ball profile 2 procs ~12-15 min): forecast ball profile >= float everywhere (ball - float >= -1e-6); run J 20 N 41 K 64 m 36 probably does not close (a J 20 head has 10 outside).

## scores (21:10 UTC)
- Float64 baseline: 1.570e-3 and a_dat 2.19e-4 reproduced exactly (score: right). F1 with the old cache: 2.45e-3 (the review's), right.
- J 20 test: ball profile minus float64 was 4.5e-8 to 7.1e-7, all >= 0 (right); profile took 607 s on 2 procs (forecast 12-15 min: right); run at J 20 did not close (eps_th 339), 10 outside (right).
- Not forecast: the plain per-power slack made the tail unsound (I1 = inf) at once; the envelope (Lemma H2x) was needed. The Cauchy estimate on majorants was 92 times above the assumed envelope: dropped.
