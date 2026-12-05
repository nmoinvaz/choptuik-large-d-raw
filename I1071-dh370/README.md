# I1071-dh370: checks of wip/i1071-notes (the single notes branches squashed onto main) and the sing_* rerun after the dd_parts fix

Machine: dh370-fedora (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB), Python 3.14.10, numpy 2.5.4, python-flint 0.9.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1071

Branch `wip/i1071-notes` at `8becc3a6` (22 commits on origin/main `fc8af861`). Run 2026-12-04, every command at `nice -n 10`.

## Contents

| Path | What it holds |
|---|---|
| `sing/data_old.json`, `sing/data_new.json` | `hp/sing_data.py` output on `hp/data/delta_all.csv` at `d8ed31c0` (`sing/delta_all_d8ed31c0.csv`) and 22 ladder records, read as text (old) and with `dd_parts.part` (new) |
| `sing/data_raw_fixed.json` | the data.json of `I1098-mac-sing` with its 1442 non-ladder Delta strings replaced by the `dd_parts.part` reading (the old input is that folder's own data.json, not copied) |
| `sing/out/old`, `sing/out/fixed` | `sing_noise.py`, `sing_types.py ratscan`, `reach`, `taylor` on the raw data.json (old) and `data_raw_fixed.json` (fixed); `sing/run_sing.sh` runs them; `times.txt` has the exits and seconds. `out/old` reproduces `I1098-mac-sing` byte for byte |
| `checks/*.log`, `checks/results.tsv` | the selftests and documented checks of the brought-in scripts (`results.tsv`: expected exit, got, seconds; its two `ell_*_dd_selftest` rows exit 1 only because that venv has no numba) |
| `checks/ell_collapse_dd_selftest*.log`, `checks/ell_vac_dd_selftest*.log` | the same four runs in a venv with numba 0.68.1: selftests exit 0, `--mutate=prod` exits 1 |
| `checks/li_*.log` | `solver/inner_large_d` checks on `I1088-mac/Sdd_D100_M8.json`: `check_mobius` (exit 0, 1.88e-14), `--mutate=Lk` (exit 1, 4.39e-3), `check_mobius_dd` (exit 0, 144 s, 9.61e-31), `noise_variable` (exit 0, 81), `--mutate=affine` (exit 1, 8.2e14), `affine_orders`, `cost_vs_D` |
| `checks/pfw_selftest.log`, `checks/e6_scale*.log`, `checks/pulls_*.log`, `checks/sigma_pairs_*.log`, `outputs/` | the `solver/inner_amp` scripts of PADE_FAR_END §19 (selftest 31 s, e6_scale_check 58 s each, pulls 42 s, sigma_pairs 3 s) and their output folders |
| `checks/eeg_gap_*.log`, `checks/eeg_gap_branch_delta_published_compare.csv` | `eeg_gap_shape.py --mutate=step` on main's csv and on the branch's own csv: exit 1 on both |
| `checks/repo_checks/` | `check_numbers.py` (2461 of 2461), its selftest, `check_links.py`, `check_la_sites`, `err_classes`, `proof_status_lint`, the quoted-number scans, the import scan, wrap_prose |
| `scripts/` | the scan scripts (`qscan.py`, `rawnum.py`, `imports_scan.py`, `cite.py`), the squash helpers `sq.sh`, `cm.sh`, the list of the 26 `hp/i1162` outputs left out of the branch with their raw location (`i1162_raw.tsv`), and the sizes of the added files (`added_sizes.tsv`) |

## sing_* after the fix

`hp/sing_data.py:38` read each Delta part as `mp.mpf(r["Delta_q%d"])`, the text reading AGENTS.md's S1 rule forbids. It reads
`dd_parts.part(...)` now. On the 1199 dd, 53 qd and 190 chain_fit records every Delta moves, by at most 2.12e-16 (dd, D 17.811394),
9.95e-17 (qd) and 1.08e-16 (chain_fit). The 22 ladder records do not move.

| Output (raw data.json, 16 ladder points) | old | fixed |
|---|---|---|
| ratscan front pole e | −0.05872 | −0.05871 |
| ratscan residue | −6.90e-04 | −6.89e-04 |
| ratscan ratio | 0.456 | 0.455 |
| taylor a_0 | 1.64389374512535751 | 1.64389374512535751 |
| taylor accepted fits | [27/2], [28/2] | [23/2], [24/2] |

The taylor a_2 and a_3 change in their last digits, and a_0's range falls from 3.8e-23 to 2.1e-23. Fifteen numbers in
`I1098-mac-sing/README.md` (lines 39, 57, 61, 88, 98, 140–144, 151, 166, 168, 185, 186) were made with the text reading and change
under the fix. The merged notes quote none of the sing_* outputs.
