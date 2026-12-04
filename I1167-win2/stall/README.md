# I1167-win2/stall: hp/stall_margin.py's selftest made deterministic, and its bar set by a rule (t5's order of 4 Dec 2026, #1167)

Machine: win2 (Windows 11, x86-64), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1167. Branch `wip/stall-margin` of choptuik-large-d
(2 commits from origin/main abcf0b20; the head is in the #1167 comment). venv-i1167fa (numpy 2.5.4, multidouble 6.7.0, hpkernel 0.1.0), venv-md670 (numpy 2.5.4,
multidouble 6.7.0, no hpkernel), venv-i1167nb (numpy 2.5.5, numba, multidouble 6.7.0, no hpkernel). The two without hpkernel run the selftest through `venvs/stub_run.py`
(the compiled module stubbed), as the new step of .github/workflows/bits.yml does.

- `noise60_eta1e-20.txt`: `stall_margin.py --noise 60` (the bar's rule: per quantity and kappa, the median, 95th percentile and maximum relative error over 60 realizations,
  each a new planted problem and rounding; largest 95th percentile 3.74e-6, so B = 4e-5, BAR = 4e-5). `noise60_eta0.txt`: the same without the planted rounding (the largest
  95th percentile is 3.65e-6: the error at kappa 0.3 is A's own float64 rounding). `noise60_eta1e-19.txt`: a rounding ten times larger: 6.66e-6, BAR below the rule, exit 1.
- `selftest.txt`, `selftest_half_curv.txt`, `selftest_no_proj.txt`, `controls.txt`: the selftest (exit 0), the two mutations (exit 1 each) and `--selftest --controls`.
  `selftest_own_errors.txt`: the selftest's own draw (seed 3, noise_seed 0) and the mutations' deviations (0.5 and 1e10, against the bar 4e-5).
- `kernels/`, `venvs/`, `md5sums.txt`: `--noise 20` under OPENBLAS_CORETYPE default, Haswell, Sandybridge and Nehalem (SkylakeX is not supported by this CPU: illegal instruction)
  and in two other venvs: the same bytes (md5 aae85f69...). `ci/`: the stall_margin step of Bits run 47339100490 (ubuntu, macOS, Windows; dispatched on 4fb2b835, the head differs by two docstring lines): the printed lines are the same on the three and on win2 except the relative error of c (1e-13, the finite-difference curvature's own rounding), 1 to 3 of 69 lines, in the third digit.
- `old_code_noise_study.txt`, `old_code_noise_study.py`: the earlier study on the old selftest (the rounding a hash of the state's bytes, z moved by up to 2 ulp: theta above the
  old bar 1e-6 in 68-78% of 60 draws).
