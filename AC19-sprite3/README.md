# AC19-sprite3: Yang–Mills self-similar profiles in odd d checked by shooting, and the exact 1/d series of d(1 − z±)

Machine: a Fly sprite (sprite 3, Linux x86-64, mpmath 1.3.0, sympy 1.14.0, python-flint 0.9.0), 2026-12-11 21:25–21:52 UTC; checks rerun on an M5 MacBook Air (arm64 macOS) the same day.
Code: choptuik-large-d `solver/harmony/magnetism/ym_ss.py` and `ym_largeD.py`, main df6c84de8. notes/HARMONY.md, "Yang–Mills in odd d", states the result. The paper (Bizoń, Glogić and Wasserman, arXiv:2602.00345 v3) was read from its PDF; the PDF and its extracted text are not kept here.

- `final/`: the final run of every check and control, each `.log` with its `.exit` (exit 0 for checks; 1 for the mutation controls and for the radius runs, which fail by the rule fixed before them). `compare_d11-21.jsonl`: the shooting solves at d = 11 to 21, two precisions.
- `blind_*`, `radius_*`, `ctl_*`, `diag_clean_noise.*`: earlier runs of the same checks, kept with their exit codes; `superseded/` and `failed_launch/` hold runs replaced by a rerun.
- `mac_rerun/`: the Mac's rerun (`summary.txt`, 12 runs as expected): the ODE control and its mutation, the roots script's own control, the recursion's polynomials, shooting at d = 11, 13, 15 and its mutation, the exact series, a blind fit and its mutation, the radius run (fails, as on the sprite) and its control, and `ym_explicit_roots.py`. Paths are shortened to CHECKOUT, MAC_OUT and VENV.
