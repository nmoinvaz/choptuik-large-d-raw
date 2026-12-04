# I1165-dh170/chainfit: regeneration of hp/data/chain_fit_vs_series.txt

Machine: dh170 (Linux x86-64, 8 threads, python 3.14.10, mpmath 1.3.0, `~/Source/choptuik-large-d/.venv`). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1165 (task from t5, 2026-12-04: D5 of my review, the stored file is stale).
Branch `wip/i1165-chainfit` from origin/main cad12fd7 (t5's message names a6cd2d60, its parent: main moved by the F424
findings commit), worktree `~/Source/choptuik-1165chain`. Run 2026-12-04 from 01:14 UTC, `nice -n 10`, one process.

## What the command is

`hp/chain_vs_series.py` prints the file. The stored file has 101 `chain` rows (T138-win2/chain, D 80 to 173.5) and 7
`delta_qd.csv` rows (D 68.5 to 73.0). So the command that makes it is

    cd hp && python3 chain_vs_series.py RAW --folders=T138-win2/chain > data/chain_fit_vs_series.txt

as notes/HELD_HARMONICS.md line 225 names it. `parts_rerun.sh`'s `chain_vs_series` step runs the default folders
(`anm-mac/run_trend_pin3_qd3,...,qd9`, the trend-held chain at D 79-86), which gives another table, so that step does not
regenerate this file. RAW = `git archive origin/main T138-win2/chain` of the raw-data repository (raw 6a81647c0),
unpacked to `~/Source/i1165chain-raw`. The script reads only `anm_pin3_D*.npz` of the folder. The plant file is the same
command with `--plant=1e-9` (header line of the stored plant file: "plant 1.0e-09").

## Criteria, written before the runs

Control A (the command reproduces the stored file): in a worktree at 07490fbf (the commit that stored both files), run the
command with and without `--plant=1e-9`. Pass: both outputs equal `git show 07490fbf:hp/data/chain_fit_vs_series{,_plant}.txt`
byte for byte. If not, stop and find the cause before the main run.

Run B (current code and data, cad12fd7), compared with the stored file by `cmp_chainfit.py` (row by row, with
`parts_diff.compare_text` on the shared rows):

| # | check | pass |
|---|---|---|
| B1 | rows only in the stored file | none |
| B2 | rows only in the new file | all `delta_qd.csv`; their number is delta_qd.csv's rows (53) less the stored 7 = 46. DD_PARTS D5 says 9 rows are missing: that is the claim under test, I report the actual number |
| B3 | the 101 chain rows | same D set; the Delta column equal as text (the states are read from the npz, not through the code that changed) |
| B4 | the 7 shared `delta_qd.csv` rows | \|Delta new - Delta stored\| <= 1.1e-15 (DD_PARTS D5's bound) |
| B5 | residual and spread columns of the shared rows | each differs by at most one unit of its last printed digit plus 1.1e-15 |
| B6 | the six `fit ... residual` lines and the `fit on N` line | reported; N equal to the stored 1165 |

`cmp_chainfit.py --mutate=shift` (3e-15 added to one Delta of the new file) and `--mutate=drop` (one chain row removed) must
exit 1; the unmutated comparison exits 0 only if B1 to B5 pass. A criterion that fails on the real run stops the work until the
cause is known; no bound is loosened.

Plant control: the regenerated plant output (`--plant=1e-9`) must show every chain row's six residuals 1.0e-9 above the
unplanted output's (per the script's docstring), and `--plant=1.1e-9` compared with the stored plant file must fail B3 on the
residual columns. The plant file is not part of the task's commit; its comparison is reported.

Quoted figures: notes/BIAS.md "The 1.1e-10 at D 215" (1.1e-10 at D 215, -1.06e-10 for 1/D degree 16, +4.0e-12 to -1.7e-9 for
the others, spread 1.8e-9, and the P4 spread 8.8e-10 at 215) and notes/HELD_HARMONICS.md lines 226-236 (the table at D 80, 100,
150, 173.5, "72 of the 101 states"). The stored file has no row above D 173.5, so the D 215 figures cannot come from it: the
code that prints them is `track_c.py real` (the "#313:" line) and `track_c.py planted` (P4). I run both on the branch and
compare each quoted number at its printed digits; `check_bias313.py --mutate=quote` (one quoted figure changed) must exit 1.
A figure that moves is requoted in notes/BIAS.md only; a moved figure in HELD_HARMONICS.md is reported to t5, not edited
(outside the task's scope).

## After the runs

All criteria above met except where VERDICT.md lists a difference (D1 to D10). Added after Run B, with their own mutations:
`check_plant.py` (P2: plant minus plain per chain row, one printed unit), `check_held.py` (the HELD_HARMONICS.md figures and
"72 of the 101"), `bias/check_p4.py` (P4). Two checker mistakes of mine are listed in VERDICT.md; no threshold in the criteria
above was changed. `runB/plant11.txt` is the `--plant=1.1e-9` run of the plant control. The pushed branch is 8e9081ef; its
`hp/data/chain_fit_vs_series.txt` equals `runB/plain.txt`.
