# I354-mac/m1_rerun: the M = 1 disc review (p2c_disc.py) rerun before and after its maxima took upper ends

Machine: the coordinator's MacBook Air (Apple M5), python-flint 0.9.0, FLINT 3.6.0, nice 10. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/354

- `unfixed/`: `p2c_disc.py --discs=all` at choptuik-large-d 42fb061a (before the change).
- `fixed/`: `--discs=all` and `--discs=all --infl=2 --tag=all_infl2` with choptuik-large-d 765442b4 (Lambda and F0 as
  the largest upper end; Python's max on overlapping balls can return a smaller ball).
- `compare.py <dir holding I992-mac/>` compares both with the stored records of I992-mac (raw d3802b7be) and exits 1 if
  any verdict differs. `compare.log` is its output: verdicts equal everywhere, the change itself moves no number, and
  the stored records differ from today's run in Lambda at 162 of 178 discs (160 inflated) by at most 7.4e-7 relative.
