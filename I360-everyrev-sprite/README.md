# I360-everyrev-sprite: raw output of the independent review of proof/A_every_M.md (#360)

Machine: Fly sprite (x86-64 Linux, 8 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360

Branch `wip/i360-every-m-review` of choptuik-large-d (base 3fa9736fb). Python: `~/venv` (python-flint 0.9.0, mpmath 1.3.0).
Centres and logs read from `I360-everyM-dh610/` and `I360-macm3/m9/` of this repository (data, not code).

- `caches/`: the jumps of `solver/inner_conv/every_m_second_look.py` as 80-digit strings, 31 reals each. `jac9_cache.json`: the
  centre, three absolute moves of norm 1e-6, three single data moved by 1e-6, two relative moves, and 20 central differences of
  step 1e-7 (40 digits). `jac9B.json`: the 20 central differences with step 1e-20 (40 digits). `jac9B2.json`: step 1e-16 (80
  digits). `jac9W2.json`, `jac9W3.json`: probes of size 1e-16 along the four weakest singular vectors (integrator settings as
  jac9B2, and rs 0.0035, K 110, step 0.04). `jacS_shift.json`, `jacS_sign.json`: the controls `--only_s --mutate=shift|sign`.
- `logs/`: every log of the review, the author's mutations (`author_mutations.out`), my forecast and its scores, the shell
  drivers, the lints, and the CSVs the runs wrote before they were copied to `solver/inner_conv/data/`.
- The first launch (path on arg 3 pi / 4, balls kept) returned inf at every moved datum; its cache and logs were deleted when
  the cause was found (python-flint's ball radii grow without bound; the code now keeps midpoints).
