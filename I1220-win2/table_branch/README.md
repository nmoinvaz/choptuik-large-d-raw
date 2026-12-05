# I1220-win2/table_branch: the gates of branch wip/i1177-below216 (code repository, from main 583f1b1b, head e6c3aa45)

The Delta tables with the full solves of D 206, 196, 187.5, 180 (the walk's), 179.5, 150 and 100 as kind direct (records: I1177-win2/below216_records), by hp/update_delta.py on the pinned raw tree
(raw-pinned-i1177: a4f16c63 plus overlays from origin/main, I1177-win2 at 8e32ac9ff or later). Logs: update_delta_below216.log (rc 0; exports, every --mutate control, err_classes, gamma), cn_below216_3.log (check_numbers: 2605 of 2608, the three quotes below),
cn_below216_full.log (--full 2634 of 2637, the same three), cn_below216_self.log (--selftest: 2608 of 2608 shifted values rejected, 18 of 18 input mutations rejected, rc 1 only through the three quotes), rank_ctl.log (the --mutate=rank control after the row_seconds guard),
cmp_readers_b216.py (algfit load_points 2254, sing_data 1410, lam_frontier 190: equal to main's).
The three failing quotes (t5's to update at the merge): notes/LADDER_BAND.md line 70 "205 rows in all" (209 now: the chain rows of D 206, 180, 150 and 100 are the ones replaced); README.md "37 full solves, D = 216.13–5×10⁴" and paper/physics/main.tex "reach from $D = 216.13$ to $5\times10^4$" (44 full solves, D = 100 to 5×10⁴); check_numbers.py's quoted numbers 205, 37, 216.13 with them.
Figures: eight SVGs from main's archive tree and from the branch, byte-identical (solver_limits.svg differs only in its footer's git hash, "?" in the archive).
