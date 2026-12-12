# I1239-win2: hp's driver loops on multisolver, checked on Windows (win2)

Machine: win2 (Intel Core Ultra 7 265K, Windows, AVX2 build). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1239

pr3/: PR 3, `newton_qd` on multisolver's ladder, by `hp/newton_qd_check.py` against the Python loop, as on the Mac
(raw `I1239-mac/upstream/pr3b`). Worktree at main 205a115a (PR 3 merged), release build of hp (maturin, avx2), multidouble
package at 40c4a553 (multidouble 7.2.0); freeze.txt lists the venv. Input state `pin5_D73.0000.npz`, sha256 cafbcebf...,
the same file as `T81/pin5_D73.0000.npz` of this repository.
- run.log: the first attempt (17:21 UTC), which stopped at the build: maturin was not on PATH.
- run2.log: the second (20:29-22:04 UTC): build, check, control.
- check2.log: PASS, every case within its bounds: far bit for bit; F, all and sel with Delta_rust - Delta_py 0, 0 and
  -1.8e-29 inside bounds 2.0e-39, 1.0e-47 and 5.2e-25.
- check2_mutate.log: the control `--mutate=state`: FAIL in all 4 cases (rc 1), as it must.
