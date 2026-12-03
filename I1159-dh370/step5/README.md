# I1159-dh370/step5: step 5 outputs of #1159 (certificate reruns for the cross-platform comparison)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1159

Commit under test: 46a332edc12883c0f99c528ce1fb14047b0ffe82 (an archive: `git archive`, so the tree is clean). 3.14.10 Linux-7.3.3-300.fc45.x86_64-x86_64-with-glibc2.44 numpy 2.5.4 python-flint 0.9.0 FLINT 3.6.0.
`fixed_point_M.py` sha256 prefix: 1f1945fa8089f4b1.
Run by `step5_run.py`; outputs are under the repository's own relative paths (data/, lemmas_M_runs/, lemma6b1_runs*/, logs/), exits.tsv has every step's exit status, step_logs/ its output.

Note (2026-12-03 12:01 UTC): this folder is the run at F = 46a332ed. Stage 1 finished (39 of 39 after the `cover_M1_control` fix of the inventory); stage 2 was stopped at 26 of 51 steps when the first-order boxes were found to hold the machine path of `fixed_point_M.py` and the commit under test became F2 = 42579187 (`certify_M.py` now records the file's name). The runs at F2 are in `../step5-F2/`.
