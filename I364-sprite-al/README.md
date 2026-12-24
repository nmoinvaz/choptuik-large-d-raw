# I364-sprite-al: raw output of the B8 bound-algebra review (b8_alg, evaluate, lipschitz, build_dq)

Machine: Fly sprite (x86-64 Linux, 8 cores), 2026-12-24, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364 . Note: proof/B8_algebra_review.md; scripts in solver/proof:
b8_alg_check.py, b8_ell_check.py, b8_lc_probe.py, b8_lc_second.py.

- `alg_check_53.log`, `alg_check_256.log`: planted-truth check of b8_alg (2799 draws an operation at 53 bits, 900 at 256).
- `alg_ctl_<NAME>.log`: the nine controls (each exit 1). `exit_codes.txt`: exit codes of the probes and second-implementation runs.
- `second_M1*.log`, `second_M3*.log`: b8_lc_second.py at M = 1 (ln n 73.89) and M = 3 (ln n 82, arc, box uniq), mutations.
- `lc3_82.jsonl`, `lc3_82.log`: the M = 3 closing record the M = 3 runs read (b8m3_lc.py scan 82 --M=3 --box=uniq --outer=arc).
- `audit_*`, `dummy*`, `dq*`: b8_lc_probe.py audit, dummy, dq, dqnodes. `conv_*`: lipschitz at eta 1e-3 and 1e-9;
  `lip_certified_eta1e-6.json` is solver/proof/b8m_lc_lip.json. `probe_lipfd_*.log`: finite differences against it.
