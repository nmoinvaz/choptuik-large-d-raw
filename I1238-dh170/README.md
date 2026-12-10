# I1238-dh170: x86 baseline of main for the multidouble 7 move

Machine: dh170-fedora (Linux x86-64, i7-7700, AVX2). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1238
Task (t5, 10 Dec 2026): build origin/main 435c8639 natively in a new venv (~/Source/venv-main-1210, worktree
~/Source/choptuik-main-1210; crates multidouble 6.10.0, multisolver 0.3.3, multishoot 5.3.2; low-memory recipe, 6 jobs), then run
`highm_check.py` against the stored references (raw repository: I1169-dh370/ref_md690, T81/scaled_main.json,
I1169-dh170/jets_md680, I1169-dh170/lu/lu_md680.json). Scripts and logs are here.

## Results (checks run 04:56 to 05:31 UTC 10 Dec 2026; versions.txt, build_main_1210.log)
| check | log | exit | result |
|---|---|---|---|
| ref --compare=I1169-dh370/ref_md690/ref_md690.json --Ms=8,16,32,48,64,80,96,128 | ref_compare.log | 0 | PASS: 192 outputs bit-identical |
| scaled --compare=T81/scaled_main.json | scaled_compare.log | 0 | PASS (22 lines bit-identical; its built-in control, scale wrong at order 7, fires) |
| jets --compare=I1169-dh170/jets_md680/jets_md680.json | jets_compare.log | 0 | PASS: 28 outputs bit-identical |
| jets --mutate=kappa (control, must fail) | jets_mutate_kappa.log | 1 | FAIL as it must: 28 of 28 outputs differ |
| lu --inputs=jets_md680.json --compare=I1169-dh170/lu/lu_md680.json (4 threads) | lu_compare.log | 0 | PASS: 31 outputs bit-identical |
| lu --mutate=norefine --Ms=32 (control, must fail) | lu_mutate_norefine.log | 1 | FAIL as it must: 16 of 20 outputs differ |
Exit codes: exit_codes_A.txt (ref, scaled), exit_codes_B.txt (jets, lu). Scripts: run_ref_scaled.sh, run_jets_lu.sh (OMP and OpenBLAS threads 1; ref and
scaled at the default 2 threads). Walls: ref 20 min, scaled 14 min.
