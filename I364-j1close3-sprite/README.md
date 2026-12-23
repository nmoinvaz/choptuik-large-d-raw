# I364-j1close3-sprite: raw output of the Lemma J1(3) closing run (#364)

Machine: Fly sprite (x86-64 Linux, 8 cores), task t5 / j1close3, 2026-12-23. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Branch `wip/i364-j1close3` of the main repository; note `proof/J1_close_M3.md`, script `solver/proof/j1_close_M3.py`.

Folders
- `b5_system_M3*.log`: `b5_system.py --M=3` and its mutations t5, cvt (Lemma 2's limit, part 1 (f)).
- `h2/`: `path_*.json` (j1_h2_path_M3.py path, 15 targets, L0 = 82), `bridge_mine.json` / `bridge_orig.json` (h2 with and without the counts of M),
  `peak_*.json` (the bootstrap peaks).
- `jarc/`: the LC(3) arc record at ln n = 82 (`lc_arc82.jsonl`, `lip82.json`) and the J-arc record `b8m3_lcj_arc_M3_L82.json`.
- `flow/`: the label flows of j1_labelflow_M3_rev.py at u* = 0.0045, 0.0072, 0.00855 (box 1e-9, tube x 5781) and `eps.json`.
- `seg/`, `inputs/`, `close/`, `m1/` (the M = 1 control), `scan/L<ln n>/` (one row of the smaller-ln n table each), `drivers/` (shell drivers that made them).
