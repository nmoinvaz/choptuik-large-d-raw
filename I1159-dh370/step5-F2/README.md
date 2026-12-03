# I1159-dh370/step5-F2: step 5 outputs of #1159 (certificate reruns for the cross-platform comparison)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1159

Commit under test: 42579187202b4305200f2859c3cae934bc602c05 (an archive: `git archive`, so the tree is clean). 3.14.10 Linux-7.3.3-300.fc45.x86_64-x86_64-with-glibc2.44 numpy 2.5.4 python-flint 0.9.0 FLINT 3.6.0.
`fixed_point_M.py` sha256 prefix: 1f1945fa8089f4b1.
Run by `step5_run.py`; outputs are under the repository's own relative paths (data/, lemmas_M_runs/, lemma6b1_runs*/, logs/), exits.tsv has every step's exit status, step_logs/ its output.

Stages 1 and 2 at F2 finished 2026-12-03 12:19 and 13:16 UTC (39 of 39, 51 of 51 steps as expected); compared with I1159-mm5/step5-F2 and I1159-win2/step5-F2 by `step5_compare.py` at 42579187: 0 problems (stage 1: 11,378 JSON leaves per machine; stage 2: 46,212). Stage 3 runs after them (chain.out); its files here are partial until its push.
Control: `refine 3 --tag=s5a` from the stored p_in run at 34fc08e3 (before #1159, numpy mode) gives the same 164 leaves as F2's `data/A_M_refine_M3_s5a.json`, none differing (steps [109, 63, 21] in each iteration); the stored `A_M_refine_M3_a.json` has [55, 32, 11], so it predates the present step-size rule.
