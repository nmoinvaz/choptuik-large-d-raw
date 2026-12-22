# I360-sprite1: independent review of Theorem A(7) on the path of radius 0.15 (#360)

Machine: a Fly sprite (x86-64 Linux, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0), 2026-12-21 22:17-23:43 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360
Code: proof/A7_review.md, solver/proof/review_360/sets_m7_indep.py and check_6b1_m7.py. The inputs are I360-win2/.

- `REPORT.md`, `forecast.md`: every command with its exit code, and the scored forecasts.
- `rerun/`: win2's step 5 commands run here, for a comparison of the logs.
- `cover/`: the covering's check, controls and the recheck of all 592 discs; c1check_far.log stands in for the log that
  I360-win2/m7_cert015/README.md cites and that folder lacks.
- `lemma6a/`, `stage3/`: lemma 6a(7) and lemma S(7) rerun, and the system's self-test at M = 7.
- `ray_h1e-9*`, `c1big*`: the C1 test of the derivative columns at h = 1e-9 on rows 0 to 11, clean and with its control.
- `discs/`: the independent certificates of 21 discs and their controls.

The recheck's one difference, disc (21, 13), is not between platforms: Windows, macOS and Linux all recheck it to
0.4480450864666756, and the stored 0.4480450853218049 came from inputs that had not been read back from a file.
