# I361-sprite/kernel: the kernels past the table, the envelope, Lemma Z for every l (10.20)

Machine: Fly sprite (x86-64 Linux, 8 cores), 2026-12-23. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: `solver/proof/route3_super.py` (modes `--tk_build`, `--tk_all`, `--tk_oos`, `--tk_second`, `--tk_b2old`, `--tk_facts`), branch `wip/i361-kernel`. Input tables are
those of folder `I361-sprite/level/` (`crude351.pkl`, `exf99_2910.pkl`); `exf21_6000.pkl` is made here by `--exact_fast 21 6000 crude351.pkl exf21_6000.pkl` (110 s).
Files: `tk2890.pkl` (the kernels of N0 = 99, rho = 13/10, indices < 2891), `tk21_5900.pkl` (N0 = 21, indices < 5901), `logs/*.log` (one per command; `*_mut_*.log` hold the
controls), `logs/exits.txt` (exit code per command).
