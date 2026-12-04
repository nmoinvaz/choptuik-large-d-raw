# I1158-dh370/step5-main2: the three stages of step 5 chained at main abcf0b20, on dh370

Machine: dh370-fedora (Fedora, i7-8700, 6 cores / 12 threads shared with another session's runs; `step5_run.py --jobs=4`, each command at `nice -n 10`, one BLAS thread). Issues: https://github.com/nmoinvaz/choptuik-large-d/issues/1159 (stage posts), https://github.com/nmoinvaz/choptuik-large-d/issues/1158 (the earlier run, `I1158-dh370/step5-main`, at d9896587).

Commit under test: abcf0b20d056cd878296aa6c5323da51673392b7 (origin/main), run from a `git archive` of that commit.
Python 3.14.10, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0 (`~/Source/venv-i800`, as step5-main). `fixed_point_M.py` sha256 prefix: 1f1945fa8089f4b1.
Stages 1, 2 and 3 run one after the other by `scripts/run_chain.sh` (one work copy, one raw folder), stages with `step5_run.py`. Stage 4 (the CI steps; `ci_la_dd` needs multidouble 6.7.0, the venv has 0.1.0) is not run.
Outputs are under the repository's own relative paths (data/, lemmas_M_runs/, lemma6b1_runs*/, logs/); `exits.tsv` has every step's exit status, `step_logs/` its output, `scripts/` the run script and its console output.

Result (2026-12-04 UTC: stage 1 12:24-12:49, stage 2 12:49-14:10, stage 3 14:10-22:00, 7 h 50 min): 196 steps (66 + 64 + 66), each with the exit status expected. Compared with `I1158-dh370/step5-main` (d9896587, f4ea564c5) by `step5_compare.py compare --stage=N --sha=1f1945fa8089f4b1 --stored=<solver/proof> step5-main2 step5-main` (`scripts/compare_stage{1,2,3}.out`: 38, 17 and 22 problems); every problem has a commit between d9896587 and abcf0b20, listed in `scripts/explained.tsv`. No JSON leaf differs between the two runs except in the files that commits regenerated (`b7_ift.json`, `lemmas_M_runs/mutations_M.json`). `scripts/selftests_abcf0b20.out` has the four selftests (all pass). Stage 4 not run (multidouble 0.1.0 in the venv; `ci_la_dd` needs 6.7.0).
