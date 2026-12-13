# polish forecasts and scoring (written 2026-12-13 17:45 UTC, before the run)

t5's forecast: call 1 lam 1, max|dz| at most 1e-6, |F| below 1e-22; Delta moves by at most 1e-14 from junk B's; the run ends at the floor in 1 or 2 calls. Stop rule: lam below 1 at call 1, or |F| above 1e-20 after call 1.

Mine (junk A's call 3 removal changed max|dz| from 8.5e-6 to 4.1e-7 at |F| 1.87e-10; the part removed scales with |F|, so at 9.6e-17 I expect the unremoved step near 4e-12):
- Call 1 lam 1 P 0.9; max|dz| at most 1e-6 P 0.85, at most 1e-9 P 0.6 (guess 4e-12, range 1e-13 to 1e-8).
- |F| after call 1 below 1e-20 (the stop rule) P 0.8, below 1e-22 P 0.55, below 1e-26 (the tol) P 0.1.
- Delta after call 1 differs from junk B's by at most 1e-14 P 0.9.
- Ends at the floor within 2 calls P 0.6, within 3 calls P 0.75; ends by the tol 1e-26 P 0.1 (the floor rule with min_cut 2 stops it first).
- Time per call alone 2350 s at 10 threads; at 8 threads beside the 10-thread walk each job runs about 2x slower (junk C beside another job was 2.9x): call 1 about 5500 s (3500 to 8000). The walk's own call time during the overlap rises 1.5x to 2.9x (P 0.7); I will report its measured call times.
