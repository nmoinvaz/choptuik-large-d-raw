# Pass criteria for the wave-map lambda_1(d) task (written before the 60/80-digit sweep; d = 3 pilot first)

Fixed before the sweep (d = 3 acceptance runs and the 30-digit seed scan had been seen; the sweep had not):
1. d = 3, `wavemap_ss.py 60 170` and `80 240` (the pilot's DPS and N): lambda_1 equals the pilot's 47 printed decimals
   (|lambda - pilot| < 1e-47; the pilot string is truncated at 47 decimals, so the remainder ~4e-48 is expected) and the two
   runs agree to < 1e-48... NOTE: threshold relaxed below (see 2) after the first run showed 1.9e-50, which is N-limited
   (0.5^170 ~ 7e-52 at the matching point), not a defect; quoted agreement is whatever is measured.
2. Two precisions (60 dps N 210, 80 dps N 280) agree on lambda_1, f'(0), f'(1), f(1) to < 1e-50 at every d
   (threshold set after the pilot at d = 6.984375 showed differences of ~4e-55; 1e-50 is five digits slacker).
3. Planted: f_0 = 2 arctan(r/sqrt(d-2)) recovered from a perturbed start with |f'(0)-2/sqrt(d-2)|,
   |f'(1)-2 sqrt(d-2)/(d-1)| < 10^-(dps/2) (d = 5: also f(1) = pi/3 and g2 = -2s/(s^2+1)^2, s = sqrt(3), with f(1)
   an unknown), at every d and both precisions. `--mutate=coef` must break it.
4. Gauge lambda = 1: the left solution equals r f'(r)/f'(0) to < 10^-(dps/2) at the matching point, every d, f_0 and f_1;
   W(1) < 10^-(dps/2) at d != 5 (at d = 5 lambda = 1 is a pole of the cone series).
5. d = 5: lambda_1 = 3 (exact, reflected gauge mode) to < 1e-50 at 80 dps.
6. Published: d = 3, 4, 5, 6 rows of BCT00/BBM17 and sigma_css, and the flat branch of matter/SIGMA.md section 5 at
   d = 6.125, 6.25, 6.5, 6.75, 6.875, to the digits quoted (half a unit of the last digit); known exceptions are
   listed in `wavemap_scan.py` (KNOWN_NO) and must be named in the report.
7. Mode count by the winding of W times the pole factor in Re in [0.25, 14], |Im| <= 7: 1 for f_0, 2 for f_1 (gauge +
   lambda_1), at d = 3, 4, 4.5, 5, 6 (30 digits).
8. Every control can fail: --mutate=coef (planted f_0 and published rows), a wrong-d run for the published rows.
