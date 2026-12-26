21:26 fields JE=300 M=270 prec=128: forecast 22-30 min; result: c_300, G_300 weighted below 1e-12, remainders < 1e-40
21:28 flatrun J80 N101 flat r_t no weight: forecast 8 min, left side 2.46e-3 (same as author), tail sound
21:53 fields M=215 JE=135: forecast 5 min; remainders e_c,e_G at j<=130 far below 1e-25 (the note's TRUNC bound ~1e-25 relative at J=128)
21:58 run_controls.sh: forecast 20 min; all exits as wanted (0 plain, 1 mutations, h2x_x13 exit 1)
SCORE (22:07 UTC): fields JE=300: 949 s (16 min, faster than the 22-30 forecast); c_300 1.49e-51, G_300 5.7e-47 (weighted by 1.25^300: 5e-18), remainders 1e-54 and 7e-50: as forecast.
SCORE flatrun: 3.5 min (not 8); left side 2.463035e-3, tail sound, 5 outside: as forecast (identical to the author's row in every printed digit).
SCORE fields M=215: 185 s; remainders at j<=130 at most 1e-34 (c 5.6e-39, G 9.9e-35): as forecast (far below the allowance 3e-25).
SCORE run_controls: all 17 exits as wanted (the tailw mutation 'wrongway' was a forced failure, replaced by keepweight and rerun); about 17 min against 20.
