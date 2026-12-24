# Forecast (written 2026-12-24 07:3x UTC)
Pilot (nk_pilot.py, float64) over rho in {0.022,0.026,0.030}, J 100-120, M 21-27 on the second solution.
Expect: nk_cert for the first solution closed with rho/radius ~ 0.52-0.65, Z 0.38-0.74. Second radius 0.049 so rho ~ 0.025-0.03; need J ~ 2/rho ~ 70-90 at least. Guess closes at rho 0.026, J 90, M 31, Jc 120 Mc 41, Z ~0.7.
Memory is 8 GB here, not 12; nk_cert J80 M45 (10 GB) will not fit: expect to need smaller blocks and a larger centre (Jc/Mc).

## Run A: centre at rho 31/1024 (08:05 UTC)
nk_cert_second.py cen_31.json 120 31 --Jc=125 --Mc=119 --stop=centre. Forecast: ~2 min per centre step, 20+ steps => ~45 min, memory < 5 GB.
Expected certificate (later): |X| 1e10, XA 2e8, C ~ 3e11, needs R < 3e-14; M2 = M+100, Lm = M2+34; Z ~0.7 (high(J=120) 0.5 + errors).
Known-value check: the all-harmonic Delta 1.49602278 cannot contain the truncated 11- and 13-harmonic values 1.4960366694, 1.4960221770 (they differ by 1.4e-5, 6e-7).
