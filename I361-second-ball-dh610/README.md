# I361-second-ball-dh610: solution 2's growing-mode count in balls, two circles

Machine: dh610 (Fedora 45, i7-12700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

solver/inner_conv/mode_cut_ball.py of branch wip/i361-ball-close, center I361-second-nk-mm5/centre_36_m131.json, head of 80 powers and 101 harmonics.

- run.csv, run_J80_N101.log: the first assembly, left side 2.103e-3, 5 outside, without the term a_Omega for the uncertainty of omega.
- run2.csv, run2_J80_N101.log, go2.log, forecast.md: the second, circle Re lambda = -0.1, 5 multipliers outside, left side 3.154e-3.
- run2_circle.csv, circle.log, forecast_circle.md: circle Re lambda = 0.5, 4 outside, left side 1.149e-3, and the control that asks for 5 (exit 1).
- ctl.log: the control of the first run. profile*.csv: time per part.
- cb_bounds.tar.xz: the column bounds of both circles; cb_before.md5: their checksums before the second circle.

The 160 steps of the monodromy (493 MB) stay on dh610 and come back from the program (the first run took 9128 s with them).
