# I1294-macm3/fft: D's FFT form against the dense products, speed and error, on macm3

Machine: macm3 (MacBook Air M3, 4 performance + 4 efficiency cores, 24 GB, macOS 26.3.1), terminal t42. No SME on this chip.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5's hc of 2026-12-15 23:48 UTC (m387), to run after the D 3.01075 run (I1274-macm3/d3107500_m320_h22/) has ended and
its DONE is reported. Nathan wants to know the FFT form (HP_FFT_DMAT=1, multidouble's DMat::use_fft) is faster and has less
error than the dense products before anyone turns it on. Nothing else runs on the machine during the four commands.
Code: ~/Source/choptuik-1294 at main 55e8acb2, hp built 2026-12-15 22:58 UTC (I1294-macm3/, banner hpkernel neon multidouble
neon), ~/Source/venv-1294/bin/python. HP_FFT_DMAT is unset in the shell (the script sets it per solver).

Inputs (git show at raw 050dbb8f4 into ~/Source/scratch-1294/inputs/, not a checkout of the live clone)
| name | path in the raw repository | M | n | bytes | sha256 |
|---|---|---|---|---|---|
| A | I1231-macm3/states/lift1231_D3.7200_M128.npz | 128 | 7169 | 131394 | 0db0e5ac863c19e6ac00b073a74869783823f5b45e330ef02fc60f926bec50f0 |
| B | I1153-mm5/states/small_D3.0140_M192.npz | 192 | 16897 | 513998 | 7cecc942f5235a98fafb62fee815ecc0dcad217c7a40b3b31f18653513284f0e |

Commands (from ~/Source/choptuik-1294/hp, nice 10, 4 threads, caffeinate -is, /usr/bin/time -l; one log each, exit code in
NAME.exit, start and end in chain.out; macOS has no `timeout`, so each limit is `perl -e 'alarm N; exec @ARGV'`, which
kills the same way). A BAD verdict does not stop the next command.
1. speed_A: fft_dmat_check.py speed A --match out --plan stored --threads 4 --reps 5   (limit 7200 s)
2. rate_A:  fft_dmat_check.py rate  A --match out --plan stored --threads 4 --strict   (limit 3600 s)
3. speed_B: fft_dmat_check.py speed B --tilt --match out --plan stored --threads 4 --reps 3   (limit 14400 s)
4. rate_B:  fft_dmat_check.py rate  B --tilt --match out --plan stored --threads 4 --strict   (limit 10800 s)

Pass criteria are the script's own (written before its first run, hp/fft_dmat_check.py docstring); each has a control
(mutate 2 on the FFT form's f64 Jacobian) that must fail the bound.
Files: chain.sh, chain.out, sample.log (every 15 s: load, free memory, the command's rss and cpu, the two busiest other
processes), top_before_*.txt, speed_A.log ... rate_B.log, *.exit.

Written 2026-12-15 23:50 UTC, before any command ran.

## Result (2026-12-16 02:01 UTC; the chain ran 2026-12-16 00:17:40 to 01:59:25 UTC; scored forecast in `forecast.md`)

All four commands exited 0 and every verdict line is OK (16 OK, 0 BAD). Nothing was run twice. No error bar is quoted: each rho is
one power-iteration estimate of the spectral radius of I - J J64^-1 (8 iterations), and each timing is one run of the pairs shown.

Error (rate, `--strict`): the FFT form's rho is below the dense form's at both inputs, and the exact J v products have the same bits.
| input | dense rho | FFT rho | FFT / dense | control rho (fails both bounds) |
|---|---|---|---|---|
| A (M 128, n 7169) | 3.345e-07 | 2.450e-07 | 0.732 | 1.092e-06 |
| B (M 192, n 16897, tilt) | 1.091e-11 | 8.351e-12 | 0.765 | 2.610e-06 |

Speed (the script's alternating pairs; median call): at A, dense 14.4 s, FFT 13.5 s (-6.0%), Jacobian -6.1%, FFT faster in
5 of 5 pairs. At B, dense 671.8 s, FFT 513.8 s (-23.5%), Jacobian -23.6%, FFT faster in 3 of 3 pairs.

What the B timings do and do not show:
- The pairs are 523.3 / 513.8 s (pair 1, -1.8%), 834.3 / 609.0 s (-27.0%) and 671.8 / 509.0 s (-24.2%). The dense calls spread 1.6 times, the FFT calls 1.2
  times, and the median dense call is pair 3's. The best call of each form (over the three pairs and the rate run) differs by -2.7% (dense 523.3 s,
  FFT 509.0 s).
- The rate run times one call per form in a fixed order (dense 573.8 s, FFT 640.7 s, control 681.1 s; FFT Jacobian +11.8% against dense), which
  is not the alternating comparison; the three calls rise in that order.
- `ab_swar` (about 100% CPU, not identified) ran 00:39:36 to 00:42:23 UTC, in the span of speed_B's pair 2 (its start is inferred from the printed times, not
  logged), and again 01:38:53 to 01:42:11 and 01:57:50 to 01:59:20 UTC in rate_B. The machine is fanless; its thermal state was not measured. The cause of the
  dense spread is not established. I did not repeat B.

At A the rate run's FFT Jacobian is -2.3% against dense; the speed run's is -6.1%.
