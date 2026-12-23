# forecast (written before the runs)
- exact tables nu<=61, J=1000, prec 2600: ~15 min; expect peaks equal to data/route3_h1_exact.csv peak_abs_u to >=6 digits, radius < 1e-20 at nu=61.
- J=2000, nu<=41, prec 1700: ~25 min; peaks equal to the J=1000 run to >= 6 digits.
- physical K=9 J=600 prec 800: ~15 min forecast; expect nu=9 rel diff to the model <= 1e-7 if the J=300 gap is the fit's
