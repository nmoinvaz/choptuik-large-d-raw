# I89-close-review-sprite: logs of the review of the code that closed the single-D gaps

Machine: a Fly sprite (x86-64 Linux, 8 cores, python-flint 0.9.0, FLINT 3.6.0).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

The note is proof/A_finite_D_close_review.md, the code solver/inner_conv/review_close_89.py and review_close_faults_89.py.

| file | what |
|---|---|
| author_cc_selftest.log | c_change_89.py --selftest as it was |
| mine_commands.log, mine_bound_all.log, mine_planted_full_300.log | the reviewer's own bound, joins and planted columns |
| faults_run.log | the 22 planted faults on the reviewed code |
| columns_e1e-8.log | columns_89.py with e moved by one part in 1e8 |
| forecast.md | the forecasts written before the runs |
| after_fix/ | the verdict (pt_check), its four faults and the 22 planted faults on the code with the review's fixes |
