# I1158-win2/long-regen: the 14 long units rerun at main 24430df0, and the regenerated files of branch wip/i1158-long

Machine win2 (Windows 11), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158. Order: t5's hc of 4 Dec 2026
(after the row in `../audit-long`): regenerate the 27 differing files with main's code, check the verdicts, list what moves, commit on
`wip/i1158-long` from origin/main, notes, inventory, `check_numbers.py --selftest`, `check_links.py`.

- Code: origin/main 24430df0 (`D:\choptuik-i1158-long`, the branch's worktree; work copy `git archive` of `solver`). The 14 units of
  `../audit-long/tools/units_w.py` as before (`run_regen.sh`: `--jobs=6 --timeout=86400`, below-normal, WMI), 04:53 to 05:40 UTC.
- `results/`, `new/`, `regen.out`: this run. Against the first run at 983dd23b every one of the 46 compared files is equal (the audit's
  compare), so the 30 commits between did not touch these units.
- `ctl_43c8c104/`: the pilot `xi0.2` at 43c8c104 with `LOHNER_ORDER=24` on Windows, against dh370's Linux regeneration
  (`I1158-dh370/pilot_B_regen`): same log, same `Gslow_inv_max` and `H_max`, `rho6a` [0.03043281120 +/- 5.9e-13] against
  [0.03043281131 +/- 2.4e-13], B differs in 724 of 733 leaves. A run at 24430df0 equals the one at 43c8c104. So the pilot is platform-dependent
  and its six files are not committed from Windows.
- `moves.md` (`../audit-long/tools/moves.py`): what moves, file by file, with the verdict flags.
- `checks/`: `check_numbers.py --selftest` (2417 of 2417 pass and reject a shifted value; 4 of 4 input mutations), `check_links.py`
  (1289 links, 0 broken) and its selftest, `step5_inventory.py selftest` and `check`, on the branch head.
- Branch `wip/i1158-long` (10 commits on origin/main 24430df0): 21 files in six commits (hull, certified cover, M = 5 first-order boxes,
  D2's w0 and chart controls, the truncation JSON), the inventory, four proof notes. Line ends LF (a Windows run writes CRLF).
