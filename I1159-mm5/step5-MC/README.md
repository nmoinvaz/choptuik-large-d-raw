# I1159-mm5/step5-MC: step 5 outputs of #1159 (certificate reruns for the cross-platform comparison)

Machine: mac.lan. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1159

Commit under test: ce1f499fd77670e3732a863a107336892a08019c (an archive: `git archive`, so the tree is clean). 3.14.10 macOS-27.2.1-arm64-arm-64bit-Mach-O numpy 2.5.4 python-flint 0.9.0 FLINT 3.6.0.
`fixed_point_M.py` sha256 prefix: 1f1945fa8089f4b1.
Run by `step5_run.py`; outputs are under the repository's own relative paths (data/, lemmas_M_runs/, lemma6b1_runs*/, logs/), exits.tsv has every step's exit status, step_logs/ its output.

Merge-candidate rerun: all three stages at ce1f499fd776 (perron_mid with the review fixes), chained as F3, stage 1 39 of 39, stage 2 51 of 51, stage 3 58 of 58 steps as expected (ended 2026-12-03 19:18:47 UTC, rc 0). To be compared bit for bit with step5-F3.
