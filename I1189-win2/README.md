# I1189-win2: the fit window to D 67.77 and the formula's constants refit (#1189)

Machine: win2 (Windows 11, x86-64, Core Ultra 7 265K), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1189. Order: t5's hc of 5 Dec 2026.

- `criteria_part1.md`: part 1's pass criteria and controls, written before any plant ran (03:11 UTC).
- `criteria_part2.md` (commit `a676ac03f`, addendum `6e6e6a938`), `criteria_part2b.md` (`4cace5595`, with part 2's result): part 2's criteria, written before the fit ran. The times written inside the files are wrong (part 2's header says 03:25 and its addendum 03:20; the commits are 03:15 and 03:16 UTC); the commit times are the record.
- `part1/` (code `hp/planted_dinf_w67.py` at wip/i1189 `bc576ebe`, copy here): `run_part1.sh` (20 runs, 10 at a time, 203 s each), `<plant>_s<seed>.json` and `.log` per run, `steps.log`, `verdict.out`: PASS, B = 3.0e-9. Started 03:13:16 UTC, ended 03:20:05.
- `part2/` (code `hp/formula_refit.py`, copy here): `formula_refit_dlo4.out/.json` (D 4-67.78: A1 and A2 fail, K3 did not fire, VOID) and `formula_refit_dlo10.out/.json` (D 10-67.78: A1, B, C, D, E pass, A2 fails by two rows at 1.53e-11, controls fire: FAIL).
- Notes on the branch `wip/i1189` (`4960cfc15`): `notes/DINF_WINDOW.md`, `notes/FORMULA_REFIT.md`, with the README lines proposed and none edited.
- `criteria_rv2.md` (`7cee25c9d`), `rv2/` (code `hp/review/rv2_planted.py --window=67.767091` at wip/i1189b `8798ff48f`): the second planted test (truth = the README's rational formula) at the window to D 67.767: N1 centre +3.42e-9, N2 -1.57e-10, N3 +5.4e-11, N4 -1.83e-8 (not graded), the control C1 outside; the old rules pass and S (|centre - o - L| <= 3.0e-9, o = 2.405e-9) holds, largest 2.56e-9: SURVIVES. `old/` is the old window's N2 rerun, equal to `hp/review/rv2_planted.log`. Each run took about 2 s.

## 5 Dec 2026, #1189c: `headline/`, the patch that moves the headline to 1.6438937454 ± 3.0×10⁻⁹

Branch `wip/i1189c` of the code repository, from origin/main `20669afa`, one commit `03adcc48`. `proposed_headline.patch` is that commit, `proposed_headline_lines.md` lists every changed
line with its old and new text, `proposed_headline_notes.md` has the decisions and the gate results, `figs_full_regen/` the five figures regenerated in full (the patch takes only their value
lines), `logs/` the runs behind the notes. Proposed for review; nothing is applied to main.
