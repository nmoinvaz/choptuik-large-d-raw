# I361-box5-win2: the box certificate for every real D from 175 to 200

- Machine: desktop-pc (Windows, 20 cores), python-flint 0.9.0, FLINT 3.6.0
- Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361
- Settings: N = 61, dN 170, K 10, J 76, M 31, M2 161, d1 28, Jc 130, Mc 71, rho 41/1024. The run was planned with M2 141 (`forecast.md`,
  `queue5.py`) and moved to 161 before the samples were made. Each sample holds 6318 = 78 x 81 columns, which is M2 161
- Code: solver/inner_conv/nk_box.py, nk_point.py, nk_fixed.py at commit 127a62bd8 (`code/COMMIT` in logs_and_scripts.tar.xz)
- Run: 26 December 2026, 10 centers, 61 samples of about 80 minutes each

| file | what it holds |
|---|---|
| box5-join.log | the verdict: CLOSES, Z 0.9626, r 6.03e-13 |
| box5-join-center.log, box5-join-inverse0.log | the two controls, which do not close (Z 12502 and 208637) |
| box45-cover.log, box45-cover-shift.log | one solution on boxes 4 and 5 at D = 200, and its control |
| box5-compare.log, box5-compare-shift.log | Delta against the 31 stored solutions and the single certificate, and its control |
| box5-record.log | the record written into the repository |
| forecast.md, bprobe.py, tauprobe.py, b5-bprobe.log, b5-tau.log | what was written and probed before the first sample, at M2 141 |
| step5.sh, runner5.py, queue5.py | the last step, the runner, and the first queue (M2 141) |
| box5_centres.tar.xz | the 10 solved centers |
| box5_join_inputs.tar.xz | the center polynomial, the 61 samples and the controls' own samples at nodes 0 and 60 |
| logs_and_scripts.tar.xz | every log, the runner and the last step's script |

The inverses (`X.npy`, 972 MB) are not stored. The controls' samples at the other nodes are copies of the true ones.
