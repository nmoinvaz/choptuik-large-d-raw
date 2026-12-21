# I360-dh170: Theorem A(7)'s lemmas on x86-64 Linux, to compare bit for bit with win2's runs

Machine: dh170 (Fedora, 4 cores / 8 threads, 31 GB; python-flint 0.9.0, FLINT 3.6.0, venv-1274). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/360. Order: t5, run directly over hc, 2026-12-21.

`m7_x86/`: main 6a85d7fc in ~/Source/choptuik-i360, started after dh170's W66 gamma job ended, 2
processes at a time, the same commands and arguments as win2's `I360-win2/m7_stage2` (start-data table and data
table) and `I360-win2/m7_stage3` (lemma S/6b0(7) at rp 0.07, lemma 6a(7) on the M = 7 certificate's exported box,
raw I360-dh610/ord28/data/A_M2_6a_M7.json). Pass: every JSON equal to win2's apart from timings (AGENTS.md: arb
arithmetic is bit for bit equal across platforms at the same python-flint and FLINT; a difference is a defect).

## Result (t5, 2026-12-21)

All four runs match win2's bit for bit apart from their seconds (python-flint 0.9.0, FLINT 3.6.0 on both).

| run | dh170 rc | compared with | compared |
|---|---|---|---|
| `fixed_point_M_table_M7` | 0 | `I360-win2/m7_stage2` | 272 JSON values, the `sec` keys dropped: identical |
| `fixed_point_M_data_M7` | 0 | `I360-win2/m7_stage2` | 32 JSON values, the `sec` keys dropped: identical |
| `lemma6_sector_M7_rp0.07_1e-6` (lemma S/6b0(7)) | 0 | `I360-win2/m7_stage3` | 101 JSON values, the `sec` keys dropped: identical |
| `lemma6a_M7_cert` (lemma 6a(7) at xi1 0.3) | 2 | `I360-win2/m7_stage3` | the log's five lines with the seconds masked: identical (832 steps, max radius of B 2.07e+01, ||I - R G_slow|| <= 2.086e+02, NOT established; no JSON on either machine) |

The input box `A_M2_6a_M7.json` is raw I360-dh610/ord28's, sha256 prefix 0fb55c22065a9db8 on both machines.
Seconds on dh170: 59, 179, 11 and 2715.
