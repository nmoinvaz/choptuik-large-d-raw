# I1158-dh170/mutcheap verdict: mutations_cheap.log regenerated at main, 13 of 13 as expected

Branch `wip/i1158-mutcheap` = 9c575da1, two commits on f3ef2182 (origin/main moved to f9246759 meanwhile, a one-line `findings.csv`
commit; no overlap). Run on dh170 (Linux x86-64, Python 3.14.10, python-flint 0.9.0), 2026-12-04 02:48:59 to 02:49:24 UTC
(25 s), `nice -n 10`, one process. Criteria: `README.md`, written before the run. Report = message to t5 and a note on #1158.

## Verdict

All eight criteria pass. The stale log's three MISMATCH lines are gone: `fp_series_M3`, `fp_series_M5` and `fp_cdrop_M3` are
`exit 0: OK` in the regenerated log, and the log ends `ALL VERDICTS AS EXPECTED: True`.

| # | check | result |
|---|---|---|
| C1 | `cd solver/proof && python3 mutations_M.py > lemmas_M_runs/mutations_cheap.log` | rc 0, stderr empty, 13 lines, 13 OK, last line True. The committed blob equals the run's stdout byte for byte (`mutations_cheap_new.log`) |
| C2 | `check_cheap_log.py` | PASS on the new log. **Fails (rc 1)** on the stale log (8 problems), on a copy with one OK turned into MISMATCH, on a copy with one line dropped, and on a copy with an exit code edited and the OK tag kept (`C2_checks.txt`) |
| C3 | new log against the stored JSON's 13 cheap entries (`--json`) | same expected word and exit code for all 13 |
| C4 | new log against the stale log | 8 of 11 common names equal in verdict and exit code, 3 differ (the three, exit 3, 3, 1 to 0); the two names the old log lacks (`S_series_M3_box`, `S_series_M5_box`) are OK (`C4_C5_checks.txt`) |
| C5 | `mutations_M.json` after the run | 21 entries, same names, all `matches` true; the 8 non-cheap entries byte-equal; of the 13 cheap entries only `sec` changed, and in `fp_m1` also one wall-clock figure in a tail ("(1 s)" to "(2 s)"), which `step5_compare.py` normalizes, and `sec` is in its IGNORE_KEYS |
| C6 | `check_numbers.py --selftest` | 2400 of 2400 pass and reject a one-unit shift, 2 of 2 input mutations rejected, before the edit (`baseline_*`) and after; the two outputs are identical. `check_numbers.py` does not read the log |
| C7 | `check_links.py`, `wrap_prose.py` | 1289 links, 0 broken; wrap_prose lists nothing for `A_lemmas_M.md`; my lines are 113, 120 and 92 columns |
| C8 | the `A_lemmas_M.md` edit | prose only; names the JSON, the three logs and which holds which entries |

## Deviations from the order

| # | item | order | done |
|---|---|---|---|
| D1 | section number | "proposed A_lemmas_M.md section 10 text" | the paragraph is in section **8** (Mutation table, "Every verdict matches"). My #1158 comment and `m2la/VERDICT.md` said 10: that was my mistake. Section 10 is Reproduce and is unchanged |
| D2 | the proposed text | apply it | applied in part. Its second half said the cheap log shows `fp_series_M3`, `fp_series_M5` and `fp_cdrop_M3` as MISMATCH and was the first run of 11 entries. After regeneration that is false, and the history is in git (the log at 4e987d15). The edit keeps the first half (verdicts are in `mutations_M.json`) and says what each of the three logs holds: cheap 13 (the output of `python3 mutations_M.py`), cover 5, jump 3, which is the JSON's 21 |
| D3 | `mutations_M.json` | not named in the order | committed with the log: the same run wrote both, and only seconds and one tail's wall-clock figure moved (C5) |
| D4 | the other two logs | not named | not regenerated: `mutations_cover.log` and `mutations_jump.log` are as committed at 4e987d15; `jump_swap_M3` alone took 2867 s there, so I did not rerun them |

```diff
-Every verdict matches (`python3 mutations_M.py --all`; the entries ran in four batches, recorded in
-`lemmas_M_runs/mutations_cheap.log`, `mutations_jump.log` and `mutations_cover.log`). Notes:
+Every verdict matches (`python3 mutations_M.py --all`; the verdicts are in `lemmas_M_runs/mutations_M.json`). The
+console output of the 21 entries is in three logs: `lemmas_M_runs/mutations_cheap.log` (the 13 cheap entries, the output
+of `python3 mutations_M.py`), `mutations_cover.log` (5) and `mutations_jump.log` (3). Notes:
```

## What this does not show

- One machine. The seconds in the log are this machine's (0.3 to 4.4 s; the stale log's were 1.7 to 27.3 s at the first run).
- Note 1 of the section still names `fp_series_M3` alone as the entry first seen not to fire. `fp_series_M5` and `fp_cdrop_M3`
  changed in the same commit (cfccdf83, `m2la/VERDICT.md`). Not edited: the order did not name it. Proposed, for the note's
  first bullet: "`fp_series_M3`, `fp_series_M5` and `fp_cdrop_M3` were first seen *not* to fire", with the rest unchanged.
- `check_cheap_log.py` checks the log's lines, not that the log was produced by the command; the committed blob equals the run's
  stdout (C1), and `run_mutcheap.sh` is the command.

## Files

```
I1158-dh170/mutcheap/
├── README.md VERDICT.md                 criteria (written first), this file
├── run_mutcheap.sh check_cheap_log.py   the command's wrapper, the checker (with its four controls in C2_checks.txt)
├── run_start.txt run_end.txt run_rc.txt run_stderr.txt mutations_cheap_new.log   the run
├── stale_log_4e987d15.txt mut_*.txt     the stale log, the three mutated copies for the controls
├── C2_checks.txt C4_C5_checks.txt       criteria C2 to C5
└── baseline_*.txt after_*.txt           C6, C7
```
