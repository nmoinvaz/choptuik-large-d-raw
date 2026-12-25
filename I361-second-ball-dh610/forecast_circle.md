Forecast, written 2026-12-25 before the run (t5). Second count for solution 2 at the circle Re lambda = 0.5, |z| = exp(0.5 pi/omega) = 1.4533,
on the stored steps of the first (J 80, N 101). Expected: four multipliers outside (moduli 5.2114, 5.2114, 4.4639, 2.1128), the exact 1.0 inside.
Left side between 1e-4 and 1e-2: the tail terms are the same, eps_th/r falls by 36%, and the head's resolvent loses its pole near the circle
(1.0 is 0.07 from the first circle, 0.45 from this one). Above 0.1, or a count other than 4, means something is wrong.
Control: the same run asked for five must exit 1. The first run's column bounds must keep their checksums.
