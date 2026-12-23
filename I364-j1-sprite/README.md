# I364-j1-sprite: Lemma J1 (the jump on the real segment by the inner flow) at M = 1 and 3, #364

Machine: Fly sprite (x86-64 Linux, 8 cores), `~/venv` (python-flint 0.9.0, FLINT 3.6.0), under `nice -n 10`, 2026-12-23 05:36 to about 06:30 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364. Branch `wip/i364-j1` of the main repository; write-up `proof/J1_lemma.md`;
scripts `solver/proof/j1_close.py`, `j1_h2.py`, `j1_planted.py`, `j1_m3.py`.

| File | What it holds |
|---|---|
| `forecast.md` | the forecast (05:55 UTC, before any J1 constant) and its score (06:20) |
| `cap_M3.txt` | lemma S at M = 3 on the real box, r_p = 0.1100 to 0.1115, k = 12: contraction and the real segment D covers |
| `inner_M3_u0.0085.json`, `.log` | `n0_inner.py --M=3 --ustar=0.0085,0.00855` (M = 3 exact flow rows: r, R~, x_Phi) |
| `lev_{r,inv}_f{1,501.8}.json`, `.log` | `n0_levers.py levers --M=3 --terms --rscale=r\|inv --f1=1\|501.8 --b8floor=64.97 --margin_cal` on the rows above and `I364-sprite/inner_M3_u0.0081.json`: ln n0(3) at u* = 0.0085, 0.00855 |
| `j1_close_M1.json`, `j1_h2_M1.json` | the closing table of Lemma J1 at M = 1 and the gap bound for W (copies of the records in `solver/proof/`) |
| `exit_codes.txt`, `logs/` | each command of the write-up with its exit code and its output |
