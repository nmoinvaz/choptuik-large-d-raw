# I1231-dh170c: M step lifts of D 5.0, 4.75 and 3.6 (#1231, round dh170c)

Machine dh170 (dh170-fedora, Linux x86-64, i7-7700, 8 threads), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1231.

Task (t5, 10 Dec 2026 10:03 UTC): three lifts of rows whose error is the M step, in order: D 5.0 (M 96 to 128), D 4.75 (M 96 to 128), D 3.6 (M 160 to 192, then 256 if 192 converges).
D 5.0 is the pilot, alone first (LANES 1, THREADS 6); if it converges inside its prediction the other two follow without waiting for t5.
Stop rules: a lift over 2x its predicted wall time, or memory over 24 GB: stop and report.

Code: main ecad16f9a (multidouble 7.2.0; newton_solve's exact-Jacobian loop on multisolver, PR 1), native build in worktree ~/Source/choptuik-1231c, venv ~/Source/venv-1231c
(`build_1231c.sh` and its log here: low-memory recipe, 6 jobs); kernel.txt logs `hpkernel.__file__`.
Driver: tools/lowd_lift.sh, tools/push_far.sh and tools/test_lowd_lift_names.sh, copied unchanged from I1231-dh170b/tools.
LIFT_ARGS for D 5.0 and 4.75: `--kc=80 --ks=200 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7` (I1231-dh170b's); none for D 3.6 (as I1231-dh170).

Start states (inputs/, copied unchanged, SHA256SUMS; the git blob of each equals the blob of its source at raw origin/main d2859b4a8):
| D | file | source folder | blob |
|---|---|---|---|
| 5.0 | lift1231_D5.0000_M96.npz | I1231-dh170b/states/ | bf1a4dde28586b9d3a5d453fea92a5050d0a03ff |
| 4.75 | lift1231_D4.7500_M96.npz | I1231-macm3b/states/ | 28049aa78e178e50ffe6d4a2eadbb9b9e99f4faa |
| 3.6 | lift1231_D3.6000_M160.npz | I1231-macm3/states/ | cfbd5679b7e900eb00c1a11ccb3cd805a61af824 |
The rows are lowD-M96 (D 5.0 and 4.75) and lowD-M160 (D 3.6) of hp/data/delta_dd.csv.

Layout: inputs/ (list.txt is the queue of the running step), desk/ (predictions before each start, results after), out/ (lift jsonl and logs), states/, run.log, push.log.

## jac_dd/: D 5.0 M 128 resumed with the exact Jacobian (10:41-10:47 UTC 10 Dec)
`jac_dd/` holds the lift of the pilot's command with `--jac=dd` added (hp/highm_check.py from main df2c8e65d on top of ecad16f9a), resumed from the call-13 checkpoint. Two exact calls cut |F| by 1.14x and less; stopped by the stop rule. See desk/jac_dd_D5.0.md. `snap/` has the checkpoint at the start of the resume and after each of the two calls.
