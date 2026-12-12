# Forecasts for the four designed-chart jobs (written 17:33 UTC 12 Dec, before the first run)

Code 8259d1c46 (python only on the 65bdff00 hp build), `--tilt --storage block --max_it 16 --newton 1 --compare --save`,
8 threads, one job at a time. Basis: the D 3.04 M 320 dense run on this machine took 21676 s for the factor (columns),
mm5's block M 384 factors took 7753-10298 s against 4116-4806 s at M 320 (x1.6-2.5), and the designed states run on
their own plan (more steps than an inherited one: p5y 4922 against 2103), which raises the column cost.

| job | factor s | peak RSS | steps | lam | sigma |
|---|---|---|---|---|---|
| 1 D 3.028 M 384 | 36000 (25000-60000) | 4.5 GB (3-7) | 6 (4-10) | 7.17 (7.05-7.35) | 7.1588, from D 3.035 (macm3) and D 3.04 |
| 2 D 3.028 M 320 | 22000 (15000-38000) | 2.8 GB (2-4) | 4 (3-7) | job 1's lam within 1e-7 | job 1's lam |
| 3 D 3.024 M 384 | 40000 (26000-70000) | 4.5 GB (3-7) | 7 (4-11) | 7.50 (7.30-7.80) | from D 3.028 (job 1) and D 3.035 |
| 4 D 3.024 M 320 | 25000 (16000-42000) | 2.8 GB (2-4) | 4 (3-7) | job 3's lam within 1e-7 | job 3's lam |

Newton step (job-wise): |F| after at most 1e-20 (bar); the first step takes more than 30 min at M 384 (job 1's check
had run 29 min without finishing it before it was stopped for --save).
Bars: chart check |F| at most 1e-13 before the step (job 1 read 2.08e-13), control above 1e-10, residual at most 1e-15,
last |dlam| at most 1e-13 |lam|, guard 0.5.

Update 17:37 UTC: t5 added `--tol 1e-15` to the main runs and changed the bars (control above 1e-10; Newton step ends
below 1e-20, else a second step, and a step cutting less than 10x stops the job; residual at most 1e-15). Job 1 was
restarted at 17:37 with it, 2 min into its first run.
