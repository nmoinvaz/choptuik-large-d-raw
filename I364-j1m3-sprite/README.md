# I364-j1m3-sprite: Lemma J1 at M = 3 (H2 by paths to real targets, H5's Groenwall value) and the review of J1_lemma 3 and 4, #364

Machine: Fly sprite (x86-64 Linux, 8 cores), `~/venv` (python-flint 0.9.0, FLINT 3.6.0), under `nice -n 10`, 2026-12-23 06:34 to about 07:30 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364. Branch `wip/i364-j1m3` of the main repository; write-ups `proof/J1_review.md`, `proof/J1_M3.md`;
scripts `solver/proof/j1_review_M1.py`, `j1_h2_M3.py`. Double precision, numerical evidence.

| File | What it holds |
|---|---|
| `forecast.md` | the forecast of Part 2 step 1 (06:46 UTC, before any M = 3 path run) and its score |
| `exit_codes.txt`, `logs/` | each command of the write-ups with its exit code (`bridge` exits 1 when some listed ln n does not close, by design) and its output |
| `path_M3.json`, `table_M3.json` | `j1_h2_M3.py path` / `table`: the path bound x at real targets (E_vol, E_plain, x per block), the spiral c chosen inside D |
| `bridge_M3_pad*.json`, `bridge_M3_Zb5_le0.0024` (log) | `bridge`: the targets per ln n and pad |
| `g_M1.json`, `g_M3.json` | `g`: H5's Groenwall value, per-point and 60-cell sums |
| `inner_M3_u0.0044.json`, `logs/inner_M3_u0.0044.log` | `n0_inner.py --M=3 --ustar=0.0044,0.00438,0.0042` (exact flow rows) |
| `lev_{r,inv}_f{1,501}.json`, `logs/lev_*.log` | `n0_levers.py levers --M=3 --terms --rscale=r\|inv --f1=1\|501.8 --b8floor=64.97 --margin_cal` on those rows and `I364-sprite/inner_M3_u0.0081.json` |
