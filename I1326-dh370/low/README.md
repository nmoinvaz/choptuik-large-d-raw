# I1326-dh370/low: the form S walk of the second solution from D 250 to D 36, with rates, fold test and Jacobian records

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

low/ holds the form S octo-double states of the second solution (M 32) released from D 220 down to D 36
(`walk/<name>/D<D>/release_ls_h<k>_D<D>.0000.npz`, with `rls.log`, `release_ls.jsonl` and `run.log`), the qd real-rate scans
at D 250 and D 100 (`rates_D250`, `rates_D100`), `forecast.md` (every forecast and its score), `meet.py` and its tables, the
fold test output (`fold_D250_D36.txt`, from `hp/second_fold.py` on `second_solution_low_D250_D36.csv`), the plain-start degree
choices (`degsel/`), the Jacobian records (`cond/`, junk-dominated, see `COND_README.txt`), the known solution's states used
(`known/`) and the scripts (`scripts/`). Branch: wip/i1326-lowcount of the code repository.
