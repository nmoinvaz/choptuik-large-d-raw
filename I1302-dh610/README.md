# I1302-dh610: stage 2 of the stretched θ grid at W56 (uniform M 320 and stretched M′ 256, 320 on a smooth chart)

Machine dh610 (i7-12700, 20 threads, 62 GB, Fedora 45). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1302

`stage2.sh` (written on the coordinator's Mac) runs after the #1301 bench's process has exited. Inputs are
`I1302-mac/stage1/` of this repository (sha256 pinned in the script): W56 with rechart.py's smooth chart (W56r) and its
mapped starts (A256, A320). Code: a worktree of main at the commit `stage2.log` names; kernel: venv-prab-M (main
556128db6, the #1301 bench's M build). Each solve: `hp/i1153/pilot.py START stage2 --threads 6 --tol 1e-26 --it_max 8
--chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3` (W56r with `--replan`), nice 10, timeout 12 h. The score is
`hp/i1302/stage2_score.py`, whose bars were fixed before this run; `verdict.txt` holds its output and
`stretched_w56.csv` its table. Results are written when the run ends; nothing here was run when this README was written.

## Results (2026-12-18, read by the coordinator)

**Stage 2** (`stage2/`, ended 08:20 UTC): FAIL (C). `verdict.txt` and `stretched_w56.csv` hold the scores.

- B1 ok: U320 |F| 6.2e-27, A256 6.8e-28, A320 6.3e-28.
- C FAIL: |Delta(U320) - Delta(W56)| = 3.383e-8 against the bar 1e-8.
- G1 ok: |Delta(A320) - Delta(A256)| = 1.762e-9. G2 ok: Delta(A320) - Delta(B384) = -1.212e-6.

**The test of C's cause** (`diag_c/`, registered on #1302 before it ran, comment 7840267564):

- The plan is ruled out: `rii.py --check_only` reads |F| 1.044e-26 on both the stored plan and U320's own
  (`chk_stored.log`, `chk_plain.log`).
- U384 is `resample_tilted.py` of U320 to M 384 (gates in `rs_u384.out`), solved with the stage 2 flags (`u384.sh`,
  `u384w56_*`; the first try stopped at the smoke gate, `u384_try1.log`). It converged to |F| 7.20e-27 at 15:01 UTC.
- `hp/i1302/chart_offset_score.py` (main fda0d55d) gives **TRUNCATION** (`verdict.txt`): d384 = Delta(U384) -
  Delta(B384) = 4.034e-9 against d320 = 3.383e-8 (ratio 0.119, bar 0.5; forecast 4.65e-9). Each chart's change from
  M 320 to 384 is -7.634e-6 (smooth) and -7.604e-6 (walk).
