# I1158-dh170/mutcheap: mutations_cheap.log regenerated at main, and A_lemmas_M.md section 8's record sentence

Machine dh170 (Linux x86-64, python-flint 0.9.0, `~/Source/choptuik-large-d/.venv`), runner claude-me. Issue: #1158 (t5's hc after
`wip/i1158-m2la` merged). Branch `wip/i1158-mutcheap`, worktree `~/Source/choptuik-1158mc`, cut from origin/main f3ef2182.
Written 2026-12-04 02:48 UTC, before the run.

## Order (t5, hc 2026-12-04)

Regenerate `mutations_cheap.log` with main's code, by its own command; all 13 must pass and the stale file's 3 failures must be
gone. Apply my proposed A_lemmas_M.md text (the proof notes are mine to edit; README and papers are t5's).
`check_numbers.py --selftest`. Branch `wip/i1158-mutcheap`, push, report the head.

## Two things I found before starting

| # | item | found |
|---|---|---|
| 1 | section number | the "Every verdict matches" paragraph is in section **8** (Mutation table, line 1205), not section 10 as I wrote in my #1158 comment 7399269954 and in VERDICT.md. Section 10 is Reproduce |
| 2 | proposed text against the regenerated log | my proposed text said `mutations_cheap.log` "shows `fp_series_M3`, `fp_series_M5` and `fp_cdrop_M3` as MISMATCH". Once the log is regenerated that is false, so the text cannot go in as written. The part that stays true is the pointer to the JSON and the three entries' history; I apply that (see VERDICT.md, D2) |

## Pass criteria

| # | check | passes when |
|---|---|---|
| C1 | `cd solver/proof && python3 mutations_M.py > lemmas_M_runs/mutations_cheap.log` | exit 0; 13 entry lines, each "OK"; last line "ALL VERDICTS AS EXPECTED: True"; no "MISMATCH" |
| C2 | `check_cheap_log.py` (written first, exits 1 on any failed criterion of C1, and also requires the entry names to equal CHEAP's in order) | exit 0 on the new log; **exit 1** on the stale log of 4e987d15 (3 MISMATCH) and on a copy of the new log with one OK changed to MISMATCH and on a copy with one line dropped |
| C3 | new log against the stored JSON's 13 cheap entries | same verdict and same exit codes for every one (the JSON's seconds differ) |
| C4 | new log against the stale log, line by line | the 11 old names: 8 equal in verdict and exit code, 3 differ (the three); the 2 names the old log lacks (`S_series_M3_box`, `S_series_M5_box`) are OK |
| C5 | the JSON after the run | 21 entries, every `matches` true, the 8 SAVED entries unchanged byte for byte, the 13 cheap entries' verdict and exit unchanged (only seconds and tail timing may move) |
| C6 | `check_numbers.py --selftest` after the edit | all checks pass; the count equals the count at origin/main before the edit (baseline run first) |
| C7 | `check_links.py`; `wrap_prose.py` | 0 broken; no over-long line from my edit |
| C8 | the A_lemmas_M.md edit | prose only, at most 120 columns, no new number that is not in a file; names the log's command |

A criterion that fails is a result, reported with its first differing line. The log is written by the command's own stdout, not
edited. If the JSON's seconds move, I commit it with the log so the two are one run, and say so.
