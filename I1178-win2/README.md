# I1178-win2: part A of #1178 on win2 (gainq.py, ladder_record.py's err_xcheck_kernel, lam_singularity.py's pinned bases)

Machine win2 (Windows 11, Python 3.14.10, AVX2 hpkernel, multidouble 6.8.0 build, `venv-i1169`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1178 (t5's order of 4 Dec 2026).
Code: branch `wip/i1178-a` of choptuik-large-d (from main 0a701923, head 1caa1ffd): `hp/gainq.py`, `hp/gainq_check.py`, `hp/ladder_record.py`, `hp/ladder_records_check.py`, `hp/lam_singularity.py`, `hp/data/lam_singularity_bases.txt`, `notes/LARGE_D_WALL.md`.
Input: this repository's `I1098-mac-a` and `I603-win2/chain_nsr` (90 jets from D 258.78 now; raw f65c5e43 has the 42 of the stored files).

- E3: `gain300_k13.out`, `gain300_k15.out` (gainq.py on D 300's final state), `g13_t{1,2,4}.out` (threads: the same 16 digits), `kg13.out` (raw tools/kstar_gain.py, the same gain), `gq_check_final.out` (gainq_check.py, exit 0), `gq_check_mut.out` (--mutate=kfreeze, exit 1).
- D6: `lrc_final.out` (ladder_records_check.py: 22 of 22 records equal the stored ones, exit 0), `lrc_control_old.out` (main's older ladder_record.py: 0 of 3, exit 1), `lrc_control_gain.out` (--mutate=gain: exit 1).
- lam_singularity: `lam_singularity/` (control, planted, real, posthoc of the documented commands with the pinned bases: exit 0, JSON, times), `ls_compare.txt` (their leaves against the stored hp/data files), `rfx_after_pin.out` (ratio_fit_exact.py after the pin, exit 0).
