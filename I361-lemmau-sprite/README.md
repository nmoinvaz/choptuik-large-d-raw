# I361-lemmau-sprite: independent review of Lemma U and the crude bounds L1 to L5, with a second program

Machine: Fly sprite choptuik-sprite4 (8 vCPU, x86-64 Linux), python-flint, 2026-12-23.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

- `derivation.md`, `forecast.md`: the reviewer's own derivation and forecast. `REPORT.md`: the report, with every command.
- `final/`: the outputs of `solver/proof/lemmau_second.py`. `amp*/`: the physical coefficients it is compared with (`amp_flint.py`).
- `t5-rerun/`: 14 commands run again from a fresh worktree (`parcheck.txt`; the job `uniform` there was called with wrong arguments by t5).
- `t5-rerun-newconst/`: the 22 commands of the cut-tail bound and its gate with x_h 0.27018.
