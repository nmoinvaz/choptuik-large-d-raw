# AC21r-sprite4: the independent review of the r⁽³⁾ enclosure (`solver/proof/implosion_r_enclose.py`): derivations, true quantities and the mutation matrix

Machine: a Fly sprite (sprite 4, Linux x86-64, python-flint 0.9.0, FLINT 3.6.0, mpmath, sympy), 2026-12-11. The reviewer had not seen the code's writing and derived the bounds first.
The fixes the review asked for, and their reruns, are in `AC21f-sprite4/`. notes/HARMONY.md, "A certified connection at r ≈ 1.0794, conditional", states the result.

- `derivations.md`: the reviewer's own derivation of the (q, T) and (p, T) equations, the invariant-curve recursion and every bound, written before reading the code's functions, then compared with the code item by item (its table of agreements and gaps).
- `scratch/`: the reviewer's checks. sympy (`chk_a.py`, `d1.py`–`d3.py`), its own long series in mpmath for the true tails and remainders (`bounds_test.py`, `bounds_check.py`, `mylib.py`), its own 130-digit r* (`my_rstar.py`, `my_rstar2.py`), and probes of the box and the residuals.
- `mut/`: the 22 mutations of the unfixed file (`make_mut.py` makes `enclose_mut.py`; `enclose_fix.py` is a trial of fixes), with their logs.
- `runs/`: the reviewer's runs of the unfixed file (centre, enclosure, selftest, planted target, displaced centre).

Paths are shortened to REVIEW_OUT, REVIEW_CHECKOUT, SPRITE_OUT_STEP1 (raw `AC21-sprite4/`) and VENV. The review found no error in the printed interval, and found bounds whose mistakes would have passed unseen; `AC21f-sprite4/` holds the fixes.
