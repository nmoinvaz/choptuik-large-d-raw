# I89-sprite: raw output of the D 50 Krawczyk test of the M = 3 join (#89)

Machine: the Fly sprite of t5's #89 task (x86-64 Linux, 8 cores), 2026-12-22. Issue: #89. Script: `solver/factored_s/join2_krawczyk.py`
(branch wip/i89-m3). `m3a_D50_M3_xl0.7.json` is the input state (the ks 82 solution); `z50_ks320_K620.json` is the state the certificate is
made from; `final_*.log` the final checks, mutations and Krawczyk runs; `join2_krawczyk.csv` the result rows; `compare_x_l.txt` the
comparisons across x_l; `scan1.log`, `majorant_D50.log`, `cert3.log` the runs with the assumption TH; `forecast.md` the forecasts.

`review/` holds the review's reruns, on a second sprite with the merged code (maxima of overlapping balls taken as upper bounds): the certificate
(`cert200.log`), the runs that must fail (`cert30`, `certbox`, `cert850`, `mut_*`), the unmutated checks (`check2.log`; `check.log` is a first try that stopped at a
missing gmpy2) and `tailtest.py`, which compares the tail theorem's bounds with the actual tails of longer series (`tail_h.log`, `tail_c.log`; `tail_h_planted.log`
must fail).
