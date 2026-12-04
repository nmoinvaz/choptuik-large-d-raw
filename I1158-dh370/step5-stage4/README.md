# I1158-dh370/step5-stage4: step 5 outputs of #1159 (certificate reruns for the cross-platform comparison)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1159

Commit under test: 85eff963ff0dadd1da1ce52b294e74945e29dbf3 (an archive: `git archive`, so the tree is clean). 3.14.10 Linux-7.3.3-300.fc45.x86_64-x86_64-with-glibc2.44 numpy 2.5.4 python-flint 0.9.0 FLINT 3.6.0.
`fixed_point_M.py` sha256 prefix: 1f1945fa8089f4b1.
Run by `step5_run.py`; outputs are under the repository's own relative paths (data/, lemmas_M_runs/, lemma6b1_runs*/, logs/), exits.tsv has every step's exit status, step_logs/ its output.
# I1158-dh370/step5-stage4: step 5's CI subset (stages 1 and 4) at main 85eff963, on dh370

Machine: dh370-fedora (Fedora 45, i7-8700). Issues: https://github.com/nmoinvaz/choptuik-large-d/issues/1159 (post), https://github.com/nmoinvaz/choptuik-large-d/issues/1158.

Commit under test: 85eff963ff0dadd1da1ce52b294e74945e29dbf3 (origin/main, 2026-12-04), run from a `git archive`. Python 3.14.10, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0, multidouble (Python package, requirements-dd.txt, commit 6462310b: 6.8.0) in `~/Source/venv-s4` (python -m venv; pip, uv is not installed here). `fixed_point_M.py` sha256 prefix: 1f1945fa8089f4b1.
Run: `scripts/run_stage4.sh` (`step5_run.py 1,4 --only=<the seven steps of CI_SUBSET>`, `--jobs=2`, `nice -n 10`, one BLAS thread); console output `scripts/stage4.out`; all 7 steps exited as expected (m1_c1 8.1 min, ci_cover_ray 0.8, ci_cover_row11 0.4, the others under 0.1).
Compared with `I1167-win2/part4/subset-dd` (NATHAN-PC, Windows 11, commit 4e1844c3) by `step5_compare.py compare --stage=1,4 --only=<the seven>`: `scripts/compare_win2.out`, 7 steps, 4 output files, 7 step logs, 1596 JSON leaves per machine, 0 problems.
