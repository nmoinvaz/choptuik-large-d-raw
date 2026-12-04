# I1165-dh170/chainfit verdict: `hp/data/chain_fit_vs_series.txt` regenerated, and notes/BIAS.md's D 215 figures

Branch `wip/i1165-chainfit` = 8e9081ef, two commits on origin/main cad12fd7 (t5's message names a6cd2d60, its parent), worktree
`~/Source/choptuik-1165chain`. Run on dh170, 2026-12-04 01:14 to 01:27 UTC, `nice -n 10`, `~/Source/choptuik-large-d/.venv`.
The criteria were written before the runs (`README.md`). Report = #1165's newest comment.

## Verdict

The command that makes the file is `cd hp && python3 chain_vs_series.py RAW --folders=T138-win2/chain`. It reproduces both stored
files byte for byte at the commit that stored them (control A), so the regenerated file is that command on today's data. It gains
46 `delta_qd.csv` rows (53 now, 7 before); the 101 chain Deltas are equal as text and every other cell moves by at most one
printed unit (1.1e-15 in Delta).

BIAS.md's figures from the file do not all hold. They do not come from the file (it stops at D 173.5): the D 215 figures come from
`hp/track_c.py real` and `planted`, and those moved at b93dc7f8, not through the stored table. The fix changes each double-double
point by at most 2.1e-16, and the degree 16 to 20 series amplify that to 1e-11 to 1.5e-10 at D 215. Requoted in BIAS.md:
distance 1.1e-10 to 1.2e-10, 1/D degree 16 -1.06e-10 to -1.18e-10, spread 1.8e-9 to 1.9e-9, the others' upper end +4.0e-12
to +8.1e-11, and P4's spread 8.8e-10 to 9.7e-10. The conclusion (the series cannot resolve chain_fit's bias; the 1/n series meets
chain_fit to 2e-13) is unchanged. HELD_HARMONICS.md's four rows and "72 of the 101" hold.

## Checks

| # | check | expected | result | |
|---|---|---|---|---|
| A | control: the command at 07490fbf, with and without `--plant=1e-9`, against `git show 07490fbf:...` | byte for byte equal | both equal (`cmp`), rc 0; the stored files at cad12fd7 equal those at 07490fbf | OK |
| B1 | rows only in the stored file | none | 0 | OK |
| B2 | rows only in the new file | all `delta_qd.csv` | 46 rows, all `delta_qd.csv` (the DD_PARTS figure of 9 is not what the data shows, D1) | OK |
| B3 | the 101 chain rows | same D set, Delta equal as text | 101 shared, 0 Delta differ | OK |
| B4 | the 7 shared `delta_qd.csv` rows | \|dDelta\| <= 1.1e-15 | max 1.000e-15 | OK |
| B5 | residual and spread columns of the 108 shared rows | within one printed unit + 1.1e-15 | 0 cells beyond, worst 0.08 of the limit | OK |
| B6 | fit lines | reported | the six fit residuals and N = 1165 equal; `parts_diff.compare_text`: 1080 numbers, 31 differ, max abs 1.11e-15 | reported |
| Bc | `cmp_chainfit.py --mutate=shift` and `--mutate=drop` | exit 1 | exit 1 (B4 at 4.0e-15), exit 1 (B1, B3) | OK |
| P1 | plant file regenerated (`--plant=1e-9`) against the stored plant file | B1-B5 pass | 46 added rows, 0 cells beyond, max 1.0e-15 | OK |
| P2 | every chain row's six residuals in the plant output vs the plain output (`check_plant.py`, 154 rows) | 1.0e-9 above, to one printed unit; qd rows equal | 0 of 924 beyond, worst 0.50 of the limit | OK |
| P2c | the same with E = 1.1e-9 (mutation); a `--plant=1.1e-9` run against the stored plant file | fires; B3 and B5 fail | 606 cells beyond, worst 100.3 of the limit, exit 1; the run: B3 101 Delta differ, B5 606 cells beyond, FAIL | OK |
| Q1 | notes/BIAS.md's new figures against the "#313:" line of `track_c.py real` at cad12fd7 (`check_bias313.py --quote=new`) | each equals the printed one at the quoted digits | all 6 equal (table below) | OK |
| Q1c | `--mutate=quote`; the old quotes against cad12fd7 | exit 1 | exit 1; the old quotes FAIL on the five that moved (distance, 1/D 16, both ends of the others, spread) and pass on the 2e-13 | OK |
| Q2 | P4 against `track_c.py planted` (`check_p4.py --quote=9.7e-10`) | the planted bias returned by each fit; spread = 9.7e-10 | holds at cad12fd7; the old quote 8.8e-10 holds at 6acc54d6 | OK |
| Q2c | `--mutate=quote`; the old quote on cad12fd7; a planted bias edited in the output | exit 1 | exit 1 each | OK |
| H | HELD_HARMONICS.md lines 226-236 (`check_held.py`): D 80, 100, 150, 173.5 at their quoted digits; "72 of the 101" | hold | all 16 values equal, 72 of 101; the stored files give the same | OK |
| Hc | `check_held.py --mutate=quote` | exit 1 | exit 1 | OK |
| S | `check_numbers.py --selftest` on 8e9081ef | exit 0 | 2396 of 2396 pass and 2396 of 2396 reject a one-unit shift; 2 of 2 input mutations rejected | OK |
| L | `check_links.py` | 0 broken | 1289 links, 0 broken | OK |

## BIAS.md "The 1.1e-10 at D 215", figure by figure (`track_c.py real`, cad12fd7)

The six differences are chain_fit minus the low-D series: 1/D 16, 1/D 18, 1/D 20, 1/n 16, 1/n 18, 1/n 20 (all numerical
evidence; the spread is the max minus the min of the six, a spread over fit choices, not an enclosure).

| figure | quoted before | printed now | requoted |
|---|---|---|---|
| distance (1/D 16) | 1.1e-10 | 1.18e-10 | 1.2e-10 |
| 1/D 16 | -1.06e-10 | -1.18e-10 | -1.18e-10 |
| others, upper end | +4.0e-12 | +8.11e-11 | +8.1e-11 |
| others, lower end | -1.7e-9 | -1.84e-9 | -1.8e-9 |
| spread | 1.8e-9 | 1.92e-9 | 1.9e-9 |
| 1/n track C series minus chain_fit | 2e-13 | +1.92e-13 | 2e-13 (holds) |
| P4 spread (planted) | 8.8e-10 | 9.70e-10 | 9.7e-10 |
| planted bias returned | -3.1e-12 | -3.1e-12 in each fit that prints it to 1e-12 | unchanged |

The six at cad12fd7: -1.18e-10, +5.96e-12, +8.11e-11, -1.84e-09, -2.21e-10, +9.46e-12.

Where the move starts (`track_c.py real` at five trees, `bias/real*.txt`):

| tree | commit | 1/D 16 | spread | 1/n track C - chain_fit |
|---|---|---|---|---|
| BIAS written (#801) | 0999e910 | -1.06e-10 | 1.76e-9 | +2.06e-13 |
| before the fix | 6acc54d6 | -1.06e-10 | 1.76e-9 | +1.72e-13 |
| before the fix | bba4eb10 | -1.06e-10 | 1.76e-9 | +1.72e-13 |
| the fix, `dd_parts.py` | b93dc7f8 | -1.18e-10 | 1.92e-9 | +1.92e-13 |
| main | cad12fd7 | -1.18e-10 | 1.92e-9 | +1.92e-13 |

P4 spread: 8.84e-10 (0999e910), 8.80e-10 (6acc54d6), 9.70e-10 (cad12fd7).

## Differences from the task and the notes

| # | item | stated | found |
|---|---|---|---|
| D1 | rows missing from the stored file | DD_PARTS.md line 142 and the task: 9 `delta_qd.csv` rows | 46: the stored file has 7 `delta_qd.csv` rows (D 68.5 to 73.0), `delta_qd.csv` has 53 (D 67.742 to 73.0). I do not know what the 9 counted |
| D2 | the file's change | "moves rows by at most 1.1e-15" | true of the 7 shared qd rows and the shared cells; the chain rows do not move at all |
| D3 | `parts_rerun.sh`'s `chain_vs_series` step "shows" the command | the step regenerates this file | no: it runs the default folders (anm-mac qd3 to qd9, D 79-86), another table. The file needs `--folders=T138-win2/chain`, as HELD_HARMONICS.md line 225 says |
| D4 | BIAS.md cites the file for the D 215 figures | the file | the file stops at D 173.5; the figures are `track_c.py`'s. BIAS.md now says so |
| D5 | the fix's size at D 215 | 1.1e-15 | 1.2e-11 to 1.5e-10 on the six differences (low-D series fitted on points that moved by at most 2.1e-16, amplified about 1e5 to 1e6) |
| D6 | "+4.0e-12" in BIAS.md | the upper end of the other five | it was the 1/D 18 value; the largest of the five was +8.44e-11 at 0999e910 and is +8.11e-11 now. Wrong before the fix as well |
| D7 | the heading "The 1.1e-10 at D 215 (#313, resolved in #801)" | 1.1e-10 | left as is: it names #313's observation, and nothing links to the anchor. For t5 to decide |
| D8 | `notes/QUAD_DOUBLE.md` line 2452 | "chain_fit's distance from the series, 1.1e-10 at 215" (and the table's -1.077e-10 at 215, from T143's states) | not edited: outside the task and its table has another source. The distance is 1.2e-10 now |
| D9 | `notes/DD_PARTS.md` line 142 | "Not regenerated: hp/data/chain_fit_vs_series.txt ... Its plant file was not rerun" | stale once this merges; not edited (outside the task) |
| D10 | the plant file `hp/data/chain_fit_vs_series_plant.txt` | not in the task | stale in the same way (108 rows against 154); `runB/plant.txt` is its regeneration and passes P1 and P2; not committed |

My own checker mistakes (no threshold of the task was changed): `check_plant.py` first demanded the plant on `delta_qd.csv` rows too
(the plant is added to the chain values only; fixed to require equal there). `check_p4.py` first used 1.1e-13 for "returns the
planted bias", which fails for the 1/n degree 16 entry because it prints as -1.02e-09 (resolution 1e-11); changed to one printed
unit of each of the two numbers, the rule of B5, and that entry is then unresolved rather than failing. `cmp_chainfit.py` on the
stored file against itself prints FAIL because B2 requires at least one added row; this is a property of the criterion.

## What this does not show

- The "-3.1e-12 release bias" in BIAS.md (the full-system step) is not in these outputs; I did not rerun it.
- The D 215 figures come from `track_c.py real`, which reads `delta_all.csv` of the checkout. That file is built from the pinned
  raw tree (`pinned_raw.sh`) while #1097 is open, so a change of that tree can move the figures again.
- The regenerated table is one build on one machine (Linux x86-64, mpmath 1.3.0 at 60 digits). Control A shows the command
  reproduces the stored file byte for byte on this machine; I did not check where the stored file was made.
- No README or paper text written.

## Files

```
I1165-dh170/chainfit/
├── README.md        criteria
├── VERDICT.md       this file
├── run_cvs.sh controlA.sh runB.sh runB_p11.sh       drivers
├── controlA/        the command at 07490fbf (plain, plant) and the stored files
├── runB/            the command at cad12fd7: plain.txt, plant.txt, plant11.txt (+ start, end, rc, commit)
├── stored_main_plain.txt stored_main_plant.txt        the stored files at cad12fd7
├── cmp_chainfit.py check_plant.py check_held.py       comparers, each with a mutation
├── cmp/             B_plain, B_plant, B_plant11, mut_shift, mut_drop, plant_ctl, plant11_ctl, held_B, bias313_new, p4_new
└── bias/            track_c.py real at five trees, planted at three, check_bias313.py, check_p4.py
```
