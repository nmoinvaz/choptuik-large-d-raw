# I1158-dh170/lascan: check_la_sites.py scans every module by discovery

Machine: dh170 (Linux x86-64, python 3.14.10, numpy 2.5.4, python-flint 0.9.0).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158 (order by t5, 4 Dec 2026, after F427).
Branch `wip/i1158-lascan`, from origin/main 3811b472. Worktree `~/Source/choptuik-1158ls`.

Task: `check_la_sites.py` scanned the import closure of 11 ENTRIES, so three float64 call sites that #1159's switch missed
(the audit's finding) sat in files outside it. Make it scan every Python module under `solver/proof` and every script that
`step5_inventory.py` runs, wherever it lives, by discovery and not by a list.

## Criteria (written before the scanner was changed)

1. **Discovery, not a list.** The scanned set is every `*.py` under `solver/proof` (all depths, minus `la.py` and `detla.py`),
   plus every script named in a command of `step5_inventory.STEPS` (resolved from `solver/proof`, so one in another directory
   is included), plus the modules those import. No file name is typed into the scanner for this purpose.
2. **A planted float64 inverse in a new, unlisted file must fire.** Planted in a new file (a new top-level file, a new file
   in a new subdirectory, and a step 5 script in a directory outside `solver/proof`): `np.linalg.inv(a)`. The old scanner
   (main's `check_la_sites.py`) must pass on the same tree (it does not see the file), the new one must exit 1.
   The control is in `--selftest` and runs on every run.
3. **Every site found is routed or exempted with a reason.** Routed through `la.py` only if it feeds a stored certificate
   output. Otherwise an EXEMPT entry (the scanner's allow rule) with a one-line reason. A new directory-wide exemption is not
   allowed: an exemption keys one file (or one function), so that a new file in a reviewed directory is still reported.
4. **No stale exemption.** Every EXEMPT key matches a real site (exit 1 otherwise, as before).
5. **Routing keeps the old path under `--la=numpy`.** For each routed site, a run in numpy mode gives the same bytes as the
   run of main's script, and the put-back of the old call is reported by the scanner (a control in `--selftest`).
6. `check_la_sites.py` exits 0 and `--selftest` exits 0 with every control firing.
7. `python3 check_numbers.py --selftest` and `python3 check_links.py` pass as before (baselines on main 3811b472 are
   recorded in `checks/`).
8. Nothing stored under `solver/proof/data` or `logs` is changed.

What the result does not claim: that a site's exemption reason is right for a platform other than this one, or that the
exempted ball and libm sites are bit-identical across platforms. Where a site feeds a stored certificate output from a script
no ENTRY runs and is not routed, its reason says so, as the precedent exemptions do (#1164).
