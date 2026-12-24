# I361-cutrev-sprite: logs of the review of A_all_truncation.md section 9.2, of the merge of nk_point.py and of the tests of --cut

Machine: a Fly sprite (x86-64 Linux, 8 cores, python-flint 0.9.0, FLINT 3.6.0) for t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361 (problems P2 and P6).
Branch `wip/i361-cut-review` (from e7b03a507); the review is `proof/A_all_truncation_review2.md`; the commands are in REPORT.md.

- `logs/`: every run's log (`cut_M*_t.log` the reruns of the table, `cut_M11_beyond*.log`, `cut_M7_shift.log`, `cut_M7_inverse.log` the controls, `final_*.log` and `final_exit.tsv` the
  checks with exit codes, `faults2_final2.log` the faulty copies, `check2_A_tight.log`, `start_M*.log` the conv.py starts).
- `p2/`: nk_point.py at 35f2d8cbf and at HEAD on the small cases (part 2 of the review); `cmp.py` compares them. `old/` is the folder with the old file.
- `centres/`: the saved centers (M = 1, 3, 5, 7) read by trunc_cut_zero_compare.py. `in/`: the START states of conv.py, `inf130.json` (copy of I361-modes/center).
- `faults2_final2/`: one folder per faulty copy with its `out.txt`. `tablelogs/`, `my_trunc_cut.csv`: the table made by trunc_cut_table.py from my logs.
- `forecast.md`, `REPORT.md`, `patches/`.
