# I413-dh170/step5: step 5 of lemma 6a's certificates on x86-64 Linux, nothing seeded

Machine: dh170 (Fedora Linux, Intel i7-7700, 4 cores / 8 threads, 32 GB, shared with #1274's gamma job on 4 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/413
Order: t5 (nathans-macbook-air-m5-3/t5), hc m453, 17 Dec 2026: the cross-machine check of #413's step 5 (`I413-mac/step5`, raw 56e25967e), on x86-64 Linux with nothing seeded.

Commit under test: ecf4904e135fe1b456e91698793a4de9314d8f55 (`git archive` extracted into `~/Source/i413-x86`, no git repository; the tree is clean). 3.14.10 Linux-7.2.11-300.fc45.x86_64-x86_64-with-glibc2.44 numpy 2.5.4 scipy 1.18.1 python-flint 0.9.0 FLINT 3.6.0.
`fixed_point_M.py` sha256 prefix: 1f1945fa8089f4b1 (the ordered 1f1945fa8089f4b1).
Venv `~/Source/venv-i413` (uv, Python 3.14.10, requirements.txt's pins). Raw clone read by `sc_lemmas_M5`: `~/Source/choptuik-large-d-raw` (its I38-macm3, I103-macm3 and I184-macm3 folders).

Run by the archive's own `solver/proof/step5_run.py` (`tools/run5.py` only hands it the checkout for `git rev-parse`, since the work copy was extracted by hand and carries `.step5_commit`), `--jobs=1 --with-deps`, one process at a time,
`nice -n 19`, OMP/OPENBLAS/MKL threads 1, in three calls (`tools/stages.sh`, the Mac's): stage 2 `--only=jump_M3,jump_M3_partial,jump_M3_coords,sc_lemmas_M3,sets_M3`;
stage 3 `--only=jump_M5,jump_M5_partial,jump_M5_coords,jump_M5_swap,sc_lemmas_M5 --rawrepo=<raw clone>`; stage 2 `--only=mutations_M_all`.
No row is seeded: `m5_chart`, `box_M5_1e-10`, `kr_M5_sub`, `exp6a_M5_sub` and `cover_M3_row0` to `row11` run here as dependencies, as do `c1box_1e-10`, `c1exp_M3`, `c1in_M3` and `cover_M3_ray`.
Outputs are under the repository's own relative paths (data/, lemmas_M_runs/, lemma6b1_runs*/, logs/); exits.tsv has every step's exit status, step_logs/ its output, calls.log the three calls.
Unit `i413x86` (systemd user, Nice 19, RuntimeMaxSec 14 h). Forecast: `forecast.md`.
