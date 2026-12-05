# I1178-win2: part A of #1178 on win2 (gainq.py, ladder_record.py's err_xcheck_kernel, lam_singularity.py's pinned bases)

Machine win2 (Windows 11, Python 3.14.10, AVX2 hpkernel, multidouble 6.8.0 build, `venv-i1169`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1178 (t5's order of 4 Dec 2026).
Code: branch `wip/i1178-a` of choptuik-large-d (from main 0a701923, head 1caa1ffd): `hp/gainq.py`, `hp/gainq_check.py`, `hp/ladder_record.py`, `hp/ladder_records_check.py`, `hp/lam_singularity.py`, `hp/data/lam_singularity_bases.txt`, `notes/LARGE_D_WALL.md`.
Input: this repository's `I1098-mac-a` and `I603-win2/chain_nsr` (90 jets from D 258.78 now; raw f65c5e43 has the 42 of the stored files).

- E3: `gain300_k13.out`, `gain300_k15.out` (gainq.py on D 300's final state), `g13_t{1,2,4}.out` (threads: the same 16 digits), `kg13.out` (raw tools/kstar_gain.py, the same gain), `gq_check_final.out` (gainq_check.py, exit 0), `gq_check_mut.out` (--mutate=kfreeze, exit 1).
- D6: `lrc_final.out` (ladder_records_check.py: 22 of 22 records equal the stored ones, exit 0), `lrc_control_old.out` (main's older ladder_record.py: 0 of 3, exit 1), `lrc_control_gain.out` (--mutate=gain: exit 1).
- lam_singularity: `lam_singularity/` (control, planted, real, posthoc of the documented commands with the pinned bases: exit 0, JSON, times), `ls_compare.txt` (their leaves against the stored hp/data files), `rfx_after_pin.out` (ratio_fit_exact.py after the pin, exit 0).
- kstar_gain.py (branch `wip/i1178-kstar-gain`): `kstar/`: `kg622.out`, `gq622.out` (kstar_gain.py and gainq.py --kfreeze 15 on D 622's final state, 12.6 and 12.8 min at 2 threads, two at once), `kgc.out` (kstar_gain_check.py, exit 0, 13 min), `kgc_mut.out` (--mutate=kfreeze, exit 1).
- part B (branch `wip/i1178-b`): `partB/`: `verify_picks.out` (export_lowD.py --verify_picks, exit 0), `mutate_pick.out` (--mutate=pick, exit 1: D 3.7, M 64 takes the 0.01..0.7 nodes' record), `delta_dd_lowD.diff` (the table's change), `err_classes_check.out` and `err_classes_controls.out` (exit 0), `check_numbers.out` (2439 of 2439 with the new check lowD_37_steps).
- part C (branch `wip/i1178-c`): `partC/`: `err_classes_check.out`, `err_classes_controls.out`, `err_classes_selftest.out` (exit 0 each; the selftest lists the one-sided spellings of runs, projector and the fits).
