# forecast, written 2026-12-15 23:50 UTC before any command runs

Basis: the D 3.01075 run's mixed Newton step took 4184 and 4386 s at n = 29441, M 320, 2431 steps, 6 threads. Scaled by
n x M^2 x steps (steps guessed 700 for A and 1500 for B) and by 6/4 threads. t5's M5 (loaded, with SME in the dense path)
gave at A: FFT -11.9% median per pair, 5 of 5 pairs faster, rho 2.45e-7 FFT against 3.35e-7 dense; at B pair 1: FFT +7.6%.
The M3 has no SME, so the dense path should be slower here and the FFT form's lead larger.

| quantity | forecast |
|---|---|
| speed_A: one newton_mixed call | 70 s (30-200) |
| speed_A: FFT median call against dense | -18% (-35 to -3); faster in 5 of 5 pairs |
| speed_A: FFT Jacobian median against dense | -25% (-45 to -5) |
| speed_A: verdicts | both OK (75%) |
| rate_A: rho dense, FFT | 3.3e-7 (1e-7 to 1e-6), 2.5e-7 (1e-7 to 1e-6) |
| rate_A: verdicts | all OK incl. strict (70%); control fails both bounds (95%) |
| speed_B: one call | 800 s (300-2400) |
| speed_B: FFT median call against dense | -5% (-25 to +12); pair 1 +3% |
| speed_B: verdicts | median OK 50%; at least 2 of 3 pairs 50% |
| rate_B: rho FFT against dense | FFT at most dense 60% (strict OK) |
| exit codes | 0, 0, 0 (50%) or 1, 0 (60%) or 1 |
| wall: speed_A / rate_A / speed_B / rate_B | 14 min (6-45) / 7 min (3-25) / 87 min (35-240) / 46 min (20-140) |
| wall, all four | 2.6 h (1.1-7) |
| rss max: A / B (both solvers resident) | 0.7 GB (0.3-1.5) / 2.3 GB (1.0-5) |
| the machine: processes above 5% CPU besides the command | none (WallpaperAerialsExtension and VTDecoderXPCService were at 5% and 2.5% at 23:50) |

Not explained: why the M5's B pair 1 was slower with the FFT form (+7.6%), and whether the M3 changes its sign.

## Scored (written 2026-12-16 02:00 UTC; the four commands ran 2026-12-16 00:17:40 to 01:59:25 UTC; every number from the logs and chain.out)

All four commands exited 0. 16 OK lines (speed_A 2, rate_A 6, speed_B 2, rate_B 6), 0 BAD.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| speed_A: one newton_mixed call | 70 s (30-200) | dense 14.3 to 19.0 s (median 14.4), FFT 13.4 to 14.4 s (median 13.5) | miss, 5 times below the point and 2 times below the bottom: the scaling by n x M^2 x steps overpredicted |
| speed_A: FFT median call against dense | -18% (-35 to -3); 5 of 5 pairs | -6.0%; 5 of 5 pairs | inside the range, 3 times smaller than the point; the pairs hit |
| speed_A: FFT Jacobian median against dense | -25% (-45 to -5) | -6.1% | inside the range, at its top edge |
| speed_A: verdicts | both OK (75%) | both OK | hit |
| rate_A: rho dense, FFT | 3.3e-7, 2.5e-7 (1e-7 to 1e-6) | 3.345e-07, 2.450e-07 (FFT / dense 0.732) | hit; equal to t5's M5 values at the printed digits |
| rate_A: verdicts | all OK incl. strict (70%); control fails both bounds (95%) | all six OK; the control (rho 1.092e-06) fails both | hit |
| speed_B: one call | 800 s (300-2400) | dense 523.3, 834.3, 671.8 s; FFT 513.8, 609.0, 509.0 s | hit |
| speed_B: FFT median call against dense | -5% (-25 to +12); pair 1 +3% | -23.5%; pair 1 -1.8%, pair 2 -27.0%, pair 3 -24.2% | median inside the range, at its bottom edge, 4.7 times the point; pair 1 miss in sign (-1.8% against +3%, 4.8 points below) |
| speed_B: verdicts | median OK 50%; at least 2 of 3 pairs 50% | both OK; 3 of 3 pairs | hit |
| rate_B: rho FFT against dense | FFT at most dense, 60% | 8.351e-12 against 1.091e-11 (FFT / dense 0.765); strict OK; control 2.610e-06 fails | hit |
| exit codes | 0, 0, 0 (50%) or 1, 0 (60%) or 1 (the row lists three codes for four commands) | 0, 0, 0, 0 | hit (all four zero) |
| wall: speed_A / rate_A / speed_B / rate_B | 14 min (6-45) / 7 min (3-25) / 87 min (35-240) / 46 min (20-140) | 2.5 / 0.8 / 61.2 / 37.2 min | speed_A and rate_A: miss, below the bottom; speed_B and rate_B: hit |
| wall, all four | 2.6 h (1.1-7) | 1.70 h | hit |
| rss max: A / B | 0.7 GB (0.3-1.5) / 2.3 GB (1.0-5) | A 0.606 (speed) and 0.549 (rate); B 1.444 (speed) and 1.382 (rate) GB; footprints 0.437, 0.390, 1.231, 1.126 GB | hit |
| the machine: processes above 5% CPU besides the command | none (WallpaperAerialsExtension, VTDecoderXPCService at 5% and 2.5%) | in 404 samples: WindowServer 377, WallpaperAerialsExtension 321, ab_swar 33 (about 100% CPU), launchd 13, loginwindow 11, mdworker_shared 5, contactsd 3, fileproviderd 3 | miss: `ab_swar`, not identified and not started by me, ran at about 100% CPU 00:39:36 to 00:42:23, 01:38:53 to 01:42:11 and 01:57:50 to 01:59:20 UTC (my sampler excludes only the python pid, so it is not shown to be outside my process tree) |

The "Not explained" line stands as written. On this chip the sign of B's pair 1 is negative (-1.8%), where the M5's was +7.6%.
