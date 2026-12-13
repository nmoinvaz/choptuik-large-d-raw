# polish forecasts and scoring (written 2026-12-13 17:45 UTC, before the run)

t5's forecast: call 1 lam 1, max|dz| at most 1e-6, |F| below 1e-22; Delta moves by at most 1e-14 from junk B's; the run ends at the floor in 1 or 2 calls. Stop rule: lam below 1 at call 1, or |F| above 1e-20 after call 1.

Mine (junk A's call 3 removal changed max|dz| from 8.5e-6 to 4.1e-7 at |F| 1.87e-10; the part removed scales with |F|, so at 9.6e-17 I expect the unremoved step near 4e-12):
- Call 1 lam 1 P 0.9; max|dz| at most 1e-6 P 0.85, at most 1e-9 P 0.6 (guess 4e-12, range 1e-13 to 1e-8).
- |F| after call 1 below 1e-20 (the stop rule) P 0.8, below 1e-22 P 0.55, below 1e-26 (the tol) P 0.1.
- Delta after call 1 differs from junk B's by at most 1e-14 P 0.9.
- Ends at the floor within 2 calls P 0.6, within 3 calls P 0.75; ends by the tol 1e-26 P 0.1 (the floor rule with min_cut 2 stops it first).
- Time per call alone 2350 s at 10 threads; at 8 threads beside the 10-thread walk each job runs about 2x slower (junk C beside another job was 2.9x): call 1 about 5500 s (3500 to 8000). The walk's own call time during the overlap rises 1.5x to 2.9x (P 0.7); I will report its measured call times.

## Scored (read 19:39 UTC 13 Dec; run 17:43:13 to 19:39:11; call 1 6758 s, total 6958 s, 8 threads beside the 10-thread walk)
Call 1: lam **0.0625**, max|dz| **3.47e-04**, |F| 9.64e-17 -> **9.04e-17** (cut 1.07), Delta 2.1834577421960447525769947 vs junk B's 2.1834577421960447535093813: dDelta **-9.32e-19**. The run's cut rule ended it after call 1 (`converged False, reason cut`); no plain call reached the floor. LU pivot range 5.8e-9 to 20.1. The stop rule (lam below 1, |F| above 1e-20) is met; the run had ended on its own at the same second, so `polish_guard.sh` never acted (no guard.out).
t5's forecast: lam 1 **missed**; max|dz| at most 1e-6 **missed** (3.5e-4); |F| below 1e-22 **missed** (9.0e-17); Delta within 1e-14 **hit** (9.3e-19); ends at the floor in 1 or 2 calls **missed** (ended in 1 call by the cut rule, |F| unchanged).
Mine: lam 1 P 0.9 **missed**; max|dz| at most 1e-6 P 0.85 **missed**, my guess 4e-12 **missed by 8 orders**; |F| below 1e-20 P 0.8 **missed**; Delta within 1e-14 P 0.9 **hit**; floor within 2 calls P 0.6 **missed**; call time 5500 s (3500 to 8000) **hit** (6758 s); the walk slowed by 1.5x to 2.9x P 0.7: its D 3.0170 call 1, started 17:39:34, was still running at 19:40 (7250 s against 2350 s alone, at least 3.1x) **missed on the high side**.
Reading (a guess, not tested): at |F| 1e-16 the residual is at its evaluation floor, and the near-null directions (sigma 1e-12 to 1e-18) turn that noise into a step of order 1e-3, so the step does not fall in proportion to |F| as it did from 1e-3 to 1e-7 in the 3.018 walk row. Delta does not feel those directions: it moved 9.3e-19 for an applied step of 2.2e-5 (max|dz| 3.47e-4 is the full step, which driver.py:395 scales by lam 0.0625 before it is applied).
