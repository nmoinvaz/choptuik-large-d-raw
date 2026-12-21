# I366-mac/arc_review: independent review of B8's arc mode (runs, controls, second computations)

Machine: Nathan's MacBook Air (Apple M5), macOS 27.0.1. Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366. Review note: `proof/B8_arc_review.md` of the main
repository, branch `review/i366-arc` (the mutation options are its commit 3bdc372f). The B8 code the runs used is that
of main 6a85d7fc, which the branch's base leaves unchanged. Every run at nice 10.

Commands, from the main repository's `solver/proof` (`ARC` = `--outer=arc --rA=2e-6 --rW=2e-6`); the runner
`review_366/run_review.sh` repeats all of them with `OUT` set to this folder.

| File | Command | What it holds |
|---|---|---|
| `base_L14.jsonl`, `.out` | `b8m_scan.py 4 14 ARC` | the arc row at ln n0 = 14, iterated from 0 (closes) |
| `base_rows.jsonl`, `.out` | `b8m_scan.py 4 73.89,60,50,40,30,20,16 ARC` | seven arc rows (all close) |
| `arc_rows_K4.jsonl` | `cat base_rows.jsonl base_L14.jsonl` | the input of the second computations |
| `h8_arc_rows.out`, `h8_arc_L14.out` | `b8m_h8.py 4 L0 --log=... ARC` | (H8)(ii) from the arc constants: proved at 73.89, 60, 50; not at 40, 30, 20, 16, 14 |
| `unmut_L14.jsonl`, `unmut_full_L73.89.jsonl` | the scan after the mutation commit | identical to `base_L14.jsonl` and to the stored `b8m_scan_K4_box.log` row, apart from time |
| `mut_gamma033_L14.jsonl`, `mut_gamma033_L20.jsonl` | `ARC --gamma0=0.33` | control: refuses at 14; closes at 20 |
| `mut_gain2_L14.jsonl`, `mut_gain2_L20.jsonl` | `ARC --mutate=gain2` | control: refuses at 14; closes at 20 |
| `mut_ray_sign_L14.jsonl` | `ARC --mutate=ray_sign` | control: refuses (s_* not positive) |
| `mut_series_L14.jsonl` | `ARC --mutate=series` | control: closes, NOT caught (the review's F4) |
| `atoms_centre.out`, `atoms_centre_mut_series.out`, `atoms_box.out` | `b8m_atoms.py 4 0 0 [--mutate=series]`, `b8m_atoms.py 4 2e-6 2e-6` | removed structural entries at the centre and over the box |
| `d0_1e7_rows.jsonl`, `.out` | `b8m_scan.py 4 14,16,20 ARC --d0=1e7` | arc mode with the light-cone offset bound d0 = 1e7 (all close) |
| `gamma02_L13.75_L13.jsonl`, `.out` | `b8m_scan.py 4 13.75,13 ARC --gamma0=0.2` | a ten times smaller far box: 13.75 closes, 13 fails |
| `p2b8_arc_L14_L16.json`, `.out` | `review_366/arc_p2b8.py --log=arc_rows_K4.jsonl --L0=14,16` | second computation (P2's mpmath-interval code) at the scan's h: closes, agrees |
| `p2b8_arc_L14_gamma033.json`, `.out` | the same with `--gamma=33/100` | its control: caught |
| `p2c_arc_L40_L20.json`, `p2c_arc_L14_L13.75.json`, `p2c_arc_L13_L11.json` (and `.out`) | `review_366/arc_p2c.py --L0=...` | second computation (#1061's independent bootstrap) in arc mode, with its own h: closes at 40, 30, 20, 14, 13.75, 13, 12; not at 11 |
| `nan_probe_L14.out`, `nan_probe_L14_mut_nan.out` | `review_366/nan_probe.py --log=arc_rows_K4.jsonl --L0=14 [--mutate=nan]` | non-finite balls in one closure test (none), and its control |
| `pitfall_check.out`, `box_check.out` | one-line python-flint checks (see the review note, section 2) | `arb(0, r)**k` and the first cell's powers; the parameter box against B5's box |
| `arc_numbers.out` | `review_366/arc_numbers.py <this folder>` | the derived numbers the review quotes |
| `chain_a.out`, `chain_b.out` | the runner's two chains | stdout of the scans (the same lines as the jsonl files) |
