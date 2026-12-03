# I1159-mm5/step5-F3: step 5 outputs of #1159 (certificate reruns for the cross-platform comparison)

Machine: mac.lan. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1159

Commit under test: 2ab9d5f44051899a87eb63495de8d391c2a3506b (an archive: `git archive`, so the tree is clean). 3.14.10 macOS-27.2.1-arm64-arm-64bit-Mach-O numpy 2.5.4 python-flint 0.9.0 FLINT 3.6.0.
`fixed_point_M.py` sha256 prefix: 1f1945fa8089f4b1.
Run by `step5_run.py`; outputs are under the repository's own relative paths (data/, lemmas_M_runs/, lemma6b1_runs*/, logs/), exits.tsv has every step's exit status, step_logs/ its output.

Stages 1 and 2 complete (stage 2: 51 of 51 steps as expected, 2026-12-03 15:14:51). Stage 3 was running when this was committed: exits.tsv ends at its first step, m5_chart; the rest of stage 3 follows in a later commit.
The step logs of the three stage-3 steps that were running (c1box_1e-13, refine_M5_a, refine_M5_b) were removed again; outputs a running step had begun to write may be partial until the stage 3 commit.

All three stages complete: stage 1 39 of 39, stage 2 51 of 51, stage 3 58 of 58 steps as expected (stage 3 ended 2026-12-03 17:05:11 UTC, rc 0).
