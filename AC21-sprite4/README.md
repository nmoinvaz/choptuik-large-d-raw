# AC21-sprite4: a ball-arithmetic enclosure of the implosion parameter r⁽³⁾(7/5), width 5.5e-59, not yet independently reviewed

Machine: a Fly sprite (sprite 4, Linux x86-64, python-flint 0.9.0, FLINT 3.6.0, Python 3.14.4), 2026-12-11 19:04–20:48 UTC; rerun on an M5 MacBook Air (arm64 macOS, python-flint 0.9.0) the same day.
Code: choptuik-large-d `solver/proof/implosion_r_enclose.py` (sha256 of the run's file in `code_sha256.txt`; main has the same code with a reworded docstring). The model is `solver/harmony/implosion/shoot_mp.py`.
What it shows, under the assumptions A1–A6 of the code's docstring: a connection from the sonic point's analytic slow branch to the saddle at infinity exists for r in an interval of width 5.5e-59 that rounds to the table's 25 digits. That this connection is the selected r⁽³⁾ (A1) and that it is unique in the box are not proved. The code has had no independent review, so the interval is not called certified.

- `runs/`: the quoted runs (selftest, center, enclose, planted targets, displaced centres, mutated ODE with its own centre), each log ending in its exit code.
- `mut/`, `mut2/`, `mut3/`, `mut_final/`, `mutation_matrix*.json`, `mutation_run*.log`, `run_mutations*.py`: the mutation matrix (selftest, enclose with the baseline centre, planted run per mutation).
- `nt/`, `nt_table.log`, `run_nt_table.py`: the width against the series order NT.
- `classify_check.py`: shoot_mp's classification on both sides of the enclosure (not part of the proof).
- `scratch/`: the chart derivation and exploration scripts.
- `mac_rerun/`: the Mac's rerun (`summary.txt`): selftest, center, enclose (the same interval to the last digit), a planted target, a displaced centre, the mutated ODE, and the planted runs of the mutations k_sign and k_noB, which must fail. Paths are shortened to CHECKOUT, MAC_OUT and VENV.
