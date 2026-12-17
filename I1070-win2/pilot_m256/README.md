# I1070-win2/pilot_m256: pilot of γ at D 3.125 at M 256 (hp/lowD_gamma.py), stopped at the first determinant

Machine win2 (Core Ultra 7 265K, 20 threads, 95.5 GB RAM). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1070 (coordinator t5, m437). Written 2026-12-17 05:43 UTC, before the run.

**Order (quoted):** pilot for the next γ toward the wall, M 256, `HP_DENSE_M_MAX=256`, `--threads=18 --polish=2 --xtol=1e-11`, no `--lam0`, BelowNormal, 90 min cap; stop if the kernel refuses M 256 or the polish leaves F above 1e-27; otherwise stop at the first determinant (or the cap). No full run. Report: polish F, first determinant's seconds, lam, sign and ln|det|, peak working set and commit, forecast of a full run from #1070's counts (7 to 18 determinants).

**Input:** `I1231-dh170/inputs/lowDhm_x0.000625-0.95_D3.1250_M256.npz`, git blob 9a45d7ae0c4472b7ef442e82b164f8a81f5e804e (tree and disk equal), meta D 3.125, M 256, kt 36, kc 100, ks 250, 18 nodes (0.000625 to 0.95), n = 19457 unknowns.
**Code:** D:/choptuik-large-d at main 02dd559d; python venv-i1239 (hpkernel pyd of 2026-12-11 20:56 UTC). Command, from D:/choptuik-large-d/hp, by `pilot256.ps1`: `python -u lowD_gamma.py D:/i1070-runs/pilot_m256/D3.125_M256.jsonl <state> --threads=18 --polish=2 --xtol=1e-11`.
**The wrapper stops the run** on: the first determinant line (the wanted end), F after the polish above 1e-27, the 90 min cap, or (my addition, to protect the D 100000 job that holds 49 GB of the 95 GB) a working set above 20 GB or commit above 28 GB (free commit at start 32 GB). It samples every 20 s (`memlog.txt`) and writes `pilot.exit`. The guess lam is the script's `lam_guess(3.125)`: the quadratic extrapolation of its table below D 3.15, not tested at this D.

**Predictions, registered before the run:**
- The kernel takes M 256 with `HP_DENSE_M_MAX=256` (about 85%); the polish ends with F below 1e-27 (about 75%; #1070's M 160 polishes gave 1.8e-30 to 8.9e-30).
- Peak working set about 12 GB and commit about 22 GB (the M 160 runs at n = 11521 peaked at 4.1 and 7.65 GB; scaled by (19457/11521)² = 2.85).
- Polish 10 to 30 min (M 160 Newton steps took 115 to 250 s on 6 threads with three runs sharing the machine; dense LU cost scales as n³, 4.8x, with 3x the threads). First determinant 5 to 20 min after the polish.
- The first determinant has sign ±1 and ln|det| near 3500 to 5000 (D 3.15 at M 160 gave 3470).
- The pilot ends inside the 90 min cap (about 70%).
