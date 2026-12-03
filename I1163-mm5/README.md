# I1163-mm5: far points' F and one Newton step at an extrapolated start, D 20000 and D 50000 (#1163)

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, 48 GB), runner of task #1163 under coordinator `nathans-macbook-air-m5-3/t5`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1163

Code: branch `wip/i1163` of the code repository, `hp/i1163/` (builder 1c116c40: `common.py` and `fit.py` are copies of
`wip/i1162` ddb3f858; main 021d7fc9 supplies `hp/harmonics_vs_D.py`). The solver is the far point's own:
`choptuik-nk/hp` at 16166226 (read-only copy, `git archive`) over its kernel `site_A_d50k` (hpkernel `.so` sha256
`7c6d3c5baff1cc553418f9281cab812e56196fe1e085fd849fdabed7ce70f8ec`), `HP_EXACT_RECIP=1 HP_EXACT_DMAT=1
HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1`, one process at nice 10, 6 threads. Every record logs these.

- `inputs_manifest.csv`: git blob, size and path of every input file. Each is a file of this repository at the path
  given (`I1098-mac-a/…`, `I1098-mm5/…`, `I1162-mac/…`, `I1162-code/…`); the runs read copies of them.
- `stageA/`: predicted states P (D 20000, D 50000), their per-block errors against the released states R, the builder's
  checks (A1, A2) and their controls, then F of P, T, R and of the perturbed P (B1-B3). `stageA_F.csv`,
  `stageA_b3.csv`, `stageA_tables.md` and `stageA_F.svg` come from `hp/i1163/f_table.py` and `graph_F.py`.
- `step2/`: the out-and-back test (S2a-S2c) on the h13 tails of the ladder, D 622 to 8000: `outback.csv` (one row per
  tested run), `outback_skipped.csv`, `outback_ref.csv` (the far points' own pairs), `outback_table.md`, `outback.svg`,
  and the logs of the run, its mutation (`--mutate=flip`, exit 1 by design) and the planted copy. Inputs: the 61 logs of
  `ladder_logs_manifest.csv`, files of this repository at `d7337c58`. To reproduce, from a clone of this repository:
  `mkdir /tmp/ll && git archive d7337c58 $(tail -n +2 I1163-mm5/step2/ladder_logs_manifest.csv | cut -d, -f1) | tar -x -C /tmp/ll`
  then, in the code repository on `wip/i1163`, `python3 -I hp/i1163/outback.py /tmp/ll outback.csv`.
- `stageB/D20000/`: F, one Newton step (`NK.step`, once) and B4 at the stored tail's start (T20000), the predicted state
  (P20000) and the released state (R20000); `stageB_D20000_steps.csv`, `stageB_tables.md`, `stageB_steps.svg`.
- `stageC/D50000/`: the same at D 50000; `stageC_D50000_steps.csv`, `stageC_tables.md`, `stageC_steps.svg` (D 20000 and D 50000 panels).
- `step3/`: `step3_estimate.csv`, `step3_tables.md`: the outers a start at P skips by the posted rule, from the stored seconds.

Criteria, posted on #1163 before any run (comment 7372725285); each can fail:

| id | check | pass |
|---|---|---|
| A1 | builder reproduces #1162's step 3 errors at D 50000 (`heldout.csv`, degree 2) and #1162's hindcast at D 20000 (`hindcast.csv`) | equal to the csv's six printed digits; control degree 1 differs 10x or more in at least 20 blocks |
| A2 | builder fed R alone returns R | every entry equal to 1e-100; control 1e-6 on one entry fires |
| B1 | T's max\|F\|, h13 step, dDelta equal the far point's first outer step | D 20000: 1.2578e-11, 2.6013e-9, -1.0027e-14. D 50000: 7.8028e-12, 1.7230e-9, -1.0898e-14. Equal to 3 digits |
| B2 | R is a solution | max\|F\| <= 1e-45; \|h13 step\|, \|dDelta\| <= 1e-30 |
| B3 | P with 1e-6 added to one block | that block's max\|F\| rises 10x or more; F(P+d) = F(P) + J d to 1e-3; control J d x (1+1e-3) fails |
| B4 | each step solves its system by a different product | \|F + J d\|/\|F\| <= 1e-20; control d x (1+1e-6) gives above 1e-8 |
| B5 | one-step rule | `NK.step` called once per state |

Predictions: H1, P's h13 step within 1% of T's, dDelta of T's sign. H2, max\|F\| at P in 1e-12..1e-8 (D 50000) and
1e-11..1e-7 (D 20000).
