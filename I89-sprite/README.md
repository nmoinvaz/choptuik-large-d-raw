# I89-sprite: raw output of the D 50 Krawczyk test of the M = 3 join (#89)

Machine: the Fly sprite of t5's #89 task (x86-64 Linux, 8 cores), 2026-12-22. Issue: #89. Script: `solver/factored_s/join2_krawczyk.py`
(branch wip/i89-m3). `m3a_D50_M3_xl0.7.json` is the input state (the ks 82 solution); `z50_ks320_K620.json` is the state the certificate is
made from; `final_*.log` the final checks, mutations and Krawczyk runs; `join2_krawczyk.csv` the result rows; `compare_x_l.txt` the
comparisons across x_l; `scan1.log`, `majorant_D50.log`, `cert3.log` the runs with the assumption TH; `forecast.md` the forecasts.

`review/` holds the review's reruns, on a second sprite with the merged code (maxima of overlapping balls taken as upper bounds): the certificate
(`cert200.log`), the runs that must fail (`cert30`, `certbox`, `cert850`, `mut_*`), the unmutated checks (`check2.log`; `check.log` is a first try that stopped at a
missing gmpy2) and `tailtest.py`, which compares the tail theorem's bounds with the actual tails of longer series (`tail_h.log`, `tail_c.log`; `tail_h_planted.log`
must fail).

`radii/` is the second task's output (a usable uniqueness radius, FACTORED_FORM_S.md 13.8; branch wip/i89-radii, a second sprite, 2026-12-22): `hall_all.csv` (all 3849 columns of
the horizon's finite-order Green function), `resolvent_c.csv` (52 of the centre's), `fd_all.csv` (the Jacobian's change along 30 directions), `gate_*.csv`, `ddiv.csv` (the divisors over D 49 to 51),
`dline/`, `dline2/` (polished states over D; `z_50.2759.json` did not converge), `REPORT.md`, `forecast.md` and the logs. **REPORT.md and the first `gate_*.csv` are before the review.** Their coupling leaves
out the join rows' scales and is 7.0 times too small, and their "Z1 < 1" and "radius" do not hold as written. The corrected runs are in `radii/review/`: `g2/` (the four gate runs), `g3/` (`--green`, the second
route to the Green function, with its control `green_m.log`), `block_check.py` (Z1 of the block form on random matrices with a known answer), `pole.py` (det L27 = 0 at D 50.27595 by separate code),
`yr.py` (the row scales), `green_check.py` (the first version of `--green`) and `ddiv_re.csv` (a rerun of D 49.9 to 50.4).
