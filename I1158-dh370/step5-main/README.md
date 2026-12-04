# I1158-dh370/step5-main: the three stages of step 5 chained at main plus the h = 1e-9 steps, on dh370

Machine: dh370-fedora (Fedora, i7-8700, 6 cores / 12 threads shared with another session's runs; `step5_run.py --jobs=4`, each command at `nice -n 10`, one BLAS thread). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158

Commit under test: d989658741dfa5003e2006c26e987734f974d36b (`wip/i1158-step5`: origin/main 1be4f911 plus the six h = 1e-9 steps of `step5_inventory.py`, which change no existing step), run from a `git archive` of that commit.
Python 3.14.10, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0. `fixed_point_M.py` sha256 prefix: 1f1945fa8089f4b1.
Stages 1, 2 and 3 run one after the other by `scripts/run_chain.sh` (one work copy, one raw folder, as I1159-mm5/step5-MC), stages with `step5_run.py`.
Outputs are under the repository's own relative paths (data/, lemmas_M_runs/, lemma6b1_runs*/, logs/); `exits.tsv` has every step's exit status, `step_logs/` its output, `scripts/` the run script and its console output.

Result (2026-12-04, `scripts/chain.out`): stage 1, 51 of 51 steps as expected (03:39-04:05 UTC); stage 2, 57 of 57 (04:05-05:21); stage 3, 58 of 58 (05:21-12:15, `--jobs=4` beside another session's runs); `exits.tsv` lists the 166 steps, none with an exit status other than the expected one.
Comparison with `I1159-mm5/step5-MC` (commit ce1f499f, mac.lan), `step5_compare.py compare --stage=N --sha=1f1945fa8089f4b1 --stored=solver/proof`: `scripts/compare_stage1.out` (30 problems, all steps and outputs absent from MC), `compare_stage2.out` (18), `compare_stage3.out` (2). `scripts/selftests_d9896587.out` has `step5_inventory.py selftest` and `check`, `step5_run.py selftest` and `step5_compare.py selftest` at d9896587 (all pass).
