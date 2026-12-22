# I366-kappa1: Lemma LC and Lemma J with the outer radius held at Z_B = 0.00849981, ln n0 = 73.89 to 20 (#366)

Machine: a Fly sprite (x86-64 Linux, 8 cores), four processes at a time under nice -n 10, 2026-12-22 02:19-03:08 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366
Code: b8m_lc.py, b8m_lcj.py, b8m_lc_numcheck.py and hj_probe.py of solver/proof with `--kappa1=0.6/73.89`; the lemma and
the table are proof/HJ_scope.md 3.6 and 3.7.

- `REPORT.md`: every command with its exit code and decisive line, and what was not done.
- `forecast.md`: the forecast written before the runs, with its score. `patches/`: the commits as made.
- `L<ln n0>.log`, `_lip.json`, `_lcj.json`, `.out`: Lemma LC's record, its Lipschitz matrix and Lemma J at each ln n0.
- `default73*`, `opt73*`: the control at 73.89 without and with the option; both equal the stored record but for the time.
- `ctl_*.out`, `controls.txt`: the refusals and mutations. `mono_check.*`: the numerical cross-check of Lemma D'.
- `mac/`: the run at ln n0 = 45 repeated on an arm64 Mac.
