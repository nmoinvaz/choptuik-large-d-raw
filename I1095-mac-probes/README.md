# I1095-mac-probes: ladder fit probes of terms not analytic at 1/n = 0, and the 10 sigma shift controls

Machine: mac (the coordinator's MacBook). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1095

Made by `hp/i1095/run_probes.sh OUT RAW` of choptuik-large-d at 6e7c4185 (branch wip/i1095-probes), with RAW the
`I1098-mac-a/ladder_records` of this repository at 891c24e43 (`git archive`). The plan, the flag criterion and the
results are in notes/LADDER_BAND.md, section "Terms not analytic at 1/n = 0". Each log ends with the run's exit code.

| files | what they are |
|---|---|
| `probe_sqrt.*`, `probe_elog.*` | T1 + c e^(1/2) and T1 + c e ln e on the 20-point ladder of record, c = 0 and 1e-27 to 1e-12 (registered) |
| `probe_e2.*`, `probe_const.*` | the probe's controls: analytic c e^2 (must exit 0) and a constant c (`--mutate=const`, must exit 1) |
| `probe_*_fine.*` | a 1-2-5 grid in c where the terms go from hidden to flagged (added after the registered runs) |
| `probe_*_X22.*` | the 22-point ladder (D 10000 and 20000 added), F 3.21474 (added after the registered runs) |
| `xcheck_*.log` | `hp/i1095/probe_crosscheck.py`: the fits' propagation by a second code (mpmath, monomial basis, QR); `power` is its mutation |
| `controls_*.{log,json}`, `control_*_A.log` | `ladder_fit.py controls`: the +30 and +10 sigma shifts at D 1000 on ladders X, A and E20; lowdeg and var |
| `real_*.{log,json}` | `ladder_fit.py real` on the 20 records: unmutated, `--mutate=shift` (+30 sigma) and `--mutate=shift10` |
| `regress/main_*.log`, `regress/branch_*.log` | the same commands on main (1ef08df8) and on the branch before its last informational line: `controls` on A and E20, lowdeg, var, `planted --ladders=H,C --sigmas=1e-22 --seeds=6`, `loocheck --ladders=C --sigmas=1e-22`, `probe --ladder=A --F=3.03 --sigma=1e-22`; the old lines are identical |
