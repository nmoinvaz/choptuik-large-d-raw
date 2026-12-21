# Stage 4 forecast, lemma 6b1(7)'s covering, written before the runs (t5, 2026-12-21)

main 6a85d7fc (CONF[7]: rho0 528, g0 525, rp 0.07, 22 rows; START_R0 0.07), --x = p^ (data/A_M2_chart_M7.json "p"),
--h = 2e-14 (the certificate's tilted box lies within p^ +- 1e-14 in every coordinate: h 1e-14 on (A, wf), and
|C x0| <= 0.41e-14 plus w <= 1e-29 on the others), --tag=_cert. The run directory lemma6b1_runs_M7_cert/ is copied here
at the end.

| step | pass | forecast | range | basis |
|---|---|---|---|---|
| probe (not rigorous) | runs | | | |
| ray --c1 | exit 0 | 3 h | 1 to 8 h | 1-2 h at M = 5 (19 components; 25 at M = 7) |
| row 21 (pilot, innermost) | exit 0 | 1 h | 0.3 to 4 h | |
| rows 0-20 over 10 processes | exit 0 each | 4 h | 2 to 12 h | 6b1(5): 5 threads, about 5 h |
| check | exit 0, C2-C8 hold | pass | | |
| c1check | exit 0 | pass | | control |
| c1check --mutate=nov | non-zero exit | fails | | mutation |

Stop: the ray or the pilot row failing stops the stage before the other rows start; t5 reports it on #360.
