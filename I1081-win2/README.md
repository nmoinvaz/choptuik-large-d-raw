# I1081-win2: c1check's inflation scaled with h (item 2, finding 10): reruns of every stored c1check log, the nov control at h = 1e-13, 1e-11, 1e-9

Machine: win2 (Windows 11, x86-64), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1081
Code: branch `wip/i1081-c1` of choptuik-large-d (from origin/main a373c7a8; the commits are in `tools/branch_head.txt`),
`solver/proof/lemma6b1_cover_M.py` (`c1_tol`, `c1_values`, `c1_excess`, `--c1tol`), `step5_inventory.py`, `fixed_point_guards.sh` (guard 6),
`check_la_sites.py`. python-flint from venv-main1157.

Written before the runs: the rule is tol = min(1e-11, 0.1 h) for h >= 1e-13 and 1e-11 below; the nov control must fire (exit 0) at h = 1e-13,
1e-11 and 1e-9 on the fundamental centre, and every stored c1check log's verdict at the fundamental zero must be unchanged. A verdict that
flips on a stored log at the fundamental zero stops the work.

- `out/`: the first batch, main's rule (a373c7a8: floor 1e-13, from d78d770e) plus the `--c1tol` option: `t13_nov` exit 3 (the control does
  not fire at h = 1e-13), `t11_old`, `exc*_old` (the fixed 1e-11 does not fire at h = 1e-11). `ray_9/11/13.log` are the rays made here.
- `out2/`: the new rule, one log per experiment, `_exits.txt` lists the exits. `r1_*` the certificate's ray (h 1.1e-9), `t9_*`, `t11_*`,
  `t13_*` rays made here at h = 1e-9, 1e-11, 1e-13 on the same centre (`rays/`), `exc1_*`, `exc2_*` the excited zeros' h = 1e-11 rays of
  `I1079-macm3/h2`, `c1ctrl1_*`, `c1ctrl2_*` the review's h = 1e-9 rays of `I1079-mac-review/out`, `m5_*` the M = 5 certificate's ray of
  `I1155-dh370/final` (h 1e-18), `m5h9_*` the M = 5 h = 1e-9 ray of `I112-macm3`. `_clean` the planted truth, `_nov` the mutation, `_old` the
  mutation with `--c1tol=1e-11`, `t13_nov_floor.log` the mutation with `--c1tol=1e-13` (main's floor), exit 3.
- `margins/`: `margins.py` and its output (`mg_*.txt`): per row the double-precision error the inflation must cover (the clean sets' excess,
  the centre's excess over the centre set) and the displacement it must stay below (the smallest excess of an off-centre point over the
  centre set, per parameter). Made before the rule was chosen.
- `compare/`: `compare_stored.py` and its output: every stored c1check log of the raw-data repository and of main (63 logs) against its rerun,
  the excess lines removed: verdicts, in/OUT patterns, set radii where they differ.
- `step5/`: the seven new steps of step5_inventory (`cover_M3_h11_*`, `cover_M3_h13_*`), run by step5_run.py from `git archive` of the branch
  head: 7 of 7 as expected.
- `checks/`: guard 6 of fixed_point_guards.sh (with the two excited rays staged under a stub RAW; guards 1 to 5 not run), the inventory's
  `check`, `check_numbers.py --selftest`, `check_links.py`, `check_la_sites.py` and its selftest.
- `rays/`: the three rays made here (h 1e-9, 1e-11, 1e-13, M = 3, centre of `lemma6b1_runs_M3_cert`).
- `tools/`: the job scripts.
