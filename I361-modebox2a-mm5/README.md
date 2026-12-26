# I361-modebox2a-mm5: the lines Re lam = -0.1 and 1.5 of the mode count for every real D from 1113.11 to 2002

Machine: macmini-m5-pro, 2026-12-24 to 2026-12-26. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

- `lines/`: the pieces (`a_p15.jsonl` for Re lam = 1.5, `a_m01_1` to `a_m01_5` for Re lam = -0.1), their logs, the checks of the operator (`c2a_*`), the two `sides2a_*`, the scripts (`mb4.sh`, `mb5.sh`) and the two programs as run, `mode_box.py` (sha256 c69e7c2db6dc) and `sub_box.py`.
- `center/box2p.poly.json.xz`: the certified center of the box 1/2000 <= e <= 13/10000; `join41.log`: its certificate, radius 1.31e-14; `nk_box2.json`: the older record of the same box (radius 3.35e-11).
- `center/box2a.poly.json.xz`: the same polynomials written for 1/2000 <= e <= 9/10000 by `sub_box.py` (they differ by 2.1e-33); `f2a.npz`: the fields made from it for the radius 2e-14.

The lines are complete when `mode_path.py f2a.npz a_m01_*.jsonl --re=-0.1` and `mode_path.py f2a.npz a_p15.jsonl --re=1.5` (solver/inner_conv/) exit 0.
