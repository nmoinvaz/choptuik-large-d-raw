# Stage 3 forecast, written before the runs (t5, 2026-12-21)

Stage 2 (`../m7_stage2/`) found that at M = 7 lemma S fails over the box at rp 0.08 (contraction 1.0365) and the old
sector lemma fails at radius 0.1 (2.6843). `radii/` measured both: lemma S holds over x^ +- 1e-6 for rp <= 0.075 and
the old sector lemma for radius <= 0.08. Lemma 6b0 needs the sector radius r_O only with r_O^2 >= R+ sin 0.4, so main
6a85d7fc adds `--rO` (0.07 at M = 7) with that check, and the covering settings for rp 0.07 (g0 525, rho0 528). Lemma
6a(7) runs its own lemma S at rp 0.075 (the flat estimate's Z = xia^2 must be at most R+/sqrt 2 = 0.003977), with
xia 0.0625, and is given the box file's p as --x (stage 2's run refused the file without it, by design).

| run | pass | forecast | range | basis |
|---|---|---|---|---|
| lemma S/6b0(7): `lemma6_sector_M.py --M=7 --rp=0.07 --k=20 --box=1e-6 --x=P7` | ALL CHECKS PASS: True, rc 0 | True | | the Mac run at the same commit |
| control `--rp=0.13 --k=10` | lemma S fails, rc 2 | rc 2 | | |
| control `--rO=0.04` | reach False, rc 2 | rc 2 | | 0.0016 < R+ sin 0.4 = 0.00191 |
| control `--mutate=series` | lemma S fails, rc 0 | rc 0 | | |
| lemma 6a(7) | rho6a < 1, rc 0 | 0.15 | 0.05 to 0.6 | 0.034 at M = 3, 0.079 at M = 5 |
| 6a steps (0.3 -> 0.0625) | | 900 | 600 to 3000 | 615 steps 0.3 -> 0.067 at M = 5 |
| 6a wall time | | 40 min | 15 min to 6 h | 666 s at M = 5 |

Stop: any pass condition not met. t5 reports it on #360 before anything else runs.
