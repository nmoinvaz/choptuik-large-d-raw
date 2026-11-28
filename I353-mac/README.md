# I353-mac: the (A, w) Krawczyk certificate of the S_1 zero with (H_omega), its planted run, mutations and the entire_cert_rig rerun

Machine: mac (macOS, Apple silicon), python-flint 0.9.0, FLINT 3.6.0, Python 3.14 (venv-314).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/353
Code: solver/proof/entire_cert_omega.py on branch wip/i353-homega of nmoinvaz/choptuik-large-d.

- entire_cert_omega_real.log, entire_cert_omega_real.json: the real stage (K 22 at w = 0.99, 1.00, 1.01) and its eight
  mutations, with exit codes.
- entire_cert_omega_planted.log, entire_cert_omega_planted.json: the planted stage and its eight mutations.
- entire_cert_rig_rerun_planted.log, entire_cert_rig_rerun_K17.log, entire_cert_rig_rerun_K17_rho1e-2.log,
  entire_cert_rig_rerun_K18.log: entire_cert_rig.py rerun after its tail-remainder fix; identical to the stored logs.
- check_numbers_selftest.log: `check_numbers.py --selftest` on the branch after the note (2262 of 2262, exit 0).

Each entire_cert_omega log's first line names the branch commit it ran on (1616bfdd, the final code).
