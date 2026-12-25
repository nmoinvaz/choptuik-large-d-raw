# I89-review-dh370: reruns and checks for the review of the finite-D certificates (#89)

Machine: dh370-fedora (x86-64 Linux, OpenBLAS, one thread each at nice 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Code: branch `wip/i89-finite-d-review` of the main repository, tip 35ed11d37 or later (the scripts used are in
`solver/inner_conv`: `nk_box_second.py`, `nk_point.py`, `nk_box_second_point.py`, `c_change_89.py`, `faulty_copies_89.py`,
`compare_records_89.py`, `nk_box_second_f89_N1.py`, `nk_box_second_f89_N2.py`). Note: `proof/A_finite_D_review.md`.

- `centre/`, `box/D/`, `nkp/`: my centers, box records and `nk_point.py` saves at D 1000 and 300.
- `faults/N1`, `faults/N2`: the box record at D 1000 with a fault in a copy of the second program.
- `logs/`: every run's log (centre_, box_, nkp_, point_mine_, point_mix1000_, cchg_ for the change of c, faulty_copies).
- `cmp/records.md`: `compare_records_89.py` against the author's records (I89-macm3).
- `point_mine.csv`: the point script on my records at D 1000 and 300 and the author's at 10^4 and 10^5; equal to
  `data/nk_box_second_point.csv` cell for cell. `point_mix1000.csv`: only D 1000 mine.
- `*.sh`, `box_parts.env`: the drivers. `forecast.md`: the forecast written before the reruns, with its score.
