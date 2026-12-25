# series678 state of work (written 12:39 UTC 25 Dec). Cap now 15:00 UTC (t5).

Worktree D:/choptuik-1326ser, branch wip/i1326-series678, pushed 222061f55 (commits: conv_walk CSVs, weak2.py + check + table,
data/conv_weak2_D74.csv, notes section 6, index). Checks passed at 222061f55: wrap_prose --since origin/main, proof_status_lint,
check_links, make_doc_index check, solver/proof/check_la_sites, check_csv_makers. weak2 check exit 0, --mutate=noouter exit 1.
Outputs D:/choptuik-1326ser-out; raw folder I1326-series-win2 (bash sync_raw.sh "msg"). Run: T=n ./run.sh NAME run/NAME.txt;
kill by cmd.exe command line *run\NAME.cmd*. 30 GB, 8 threads. t5 = nathans-macbook-air-m5-3/t5.
Scripts: ls.py, lsgrid.py, sv.py, table.py, prof.py, lmrow.py (--start=), lmfree.py, polish.py, blend.py.

## Results at D 74, a 0.030
- 8 (root A): M17/21/25 J130 1.63555820 / 1.63557220 / 1.63541282, M17 J150 1.63553832. A 6.1012, h3/A 0.1771. States
  states/table74/i8_*. First start: blend of 3..7 (lr8b -> lf8 -> a8 -> ls.py).
- X (root B): second start from blend of 5,6,7 ends at Delta 1.65193312, A 6.1626, h3/A 0.1809, |R| 4.7e-14, M17 J130
  (states/rootB_17.npz). So 8 is NOT confirmed by a second start.
- 7: M17/21/25 1.63366174 / 1.63362070 / 1.63380913. 6: 1.63629035 / 1.63582807.
- Running: rb (X at M 21 + profiles), wa (8 at a 0.025, M17/21/25).

## t5's order (12:37)
1. X at M21 and M17 J150 to the floor; compare moves with 8's (1.4e-5, 2e-5). Forecast + naming rule written first.
2. If X survives: M25, profile vs 6,7,8, h5/h3, h7/h5.
3. 8 independent: states 3..7 at D 76, ladder law there (never from a D 74 8 state), solve, move to D 74; same Delta to 1e-6 at M17
   = confirmed.
Then report, format-patch, REPORT.md, REPORT_1326ser.md (last commit), hc verdict + tip.

## t5 order 13:05 (after F38)
- 8 is NOT established: a .025 gives 1.6471 against 1.6356 at a .030. Tests: (a) a .025 root back to a .030 [run back], (b) J 160 at a .025 [run aJ16],
  (c) a .035/.033 at M17 J130 from the a .030 root, (d) radius, tail_j, tail_mu, |R| at J+20 (zeros) and that over sigma_2 for 6, 7, 8 at each a,
  (e) if (d) explains it: best a by residual at J+20, J 160-180 there. Forecast first. D 76 third start waits.
- States: w8a_17_root, w8a_21 (a .025), ls8b_D74, ls8_21, w8_25 (a .030), bl76_3..7 (D 76).

## 13:15 t5: jstep is the measure. Added weak2.py jstep + uncommitted. 8 counts as solved when: J160/180 at a .025 ends within its own jstep of 1.6355, and a .033 or .035 agrees the same way; then row Delta at a .030 J150 M25, err = max(J step, M step, a step). diag stopped after 3 rows (6a030, 8a030, 8a025).

## Task done 13:57: tip 14f5a7d3c (report commit on 8c1e65c6e), raw d5f7bbd22, REPORT.md written, t5 told. Nothing runs.
