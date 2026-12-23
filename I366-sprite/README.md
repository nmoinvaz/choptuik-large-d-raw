# I366-sprite: the exact-flow chain of Theorem B(1), its repair, its review and the rerun

Machine: choptuik-sprite3 (x86-64 Linux, python-flint 0.9.0, FLINT 3.6.0).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366

- `repair/`: the runs behind proof/B_chain.md section 16 at main 13ecc0bb (n0 = e^84.60), with their report.
- `review16/`: the independent review (notes/B_chain_review16.md), its scripts and mutation runs.
- `repair_rerun/`: 23 reruns and controls of the repaired chain on a separate checkout, `par.log` has the exit codes; `aud/` the float64 audit runs.
