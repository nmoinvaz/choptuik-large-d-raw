# Forecast: D 3.425 M 256 -> 320 (tag lift1231t), written 2026-12-11 20:07 UTC, before the run
Command (from hp/, nice -n 10, 10 threads): highm_check.py lift --M=320 --start=inputs/lift1231_D3.4250_M256.npz --tag=lift1231t
--accept=1e-25 --floor_ratio=0.1 --jac=f64 --kc=100 --ks=600 --nodes=0.000313,0.005,...,0.9,0.95 --renode_h=0.001 --no_dtau_timing.
Reference: D 3.4 M 320 (macm3h, 8 threads): start |F| 1.28e-11, call 1 lam 1 to 5.7e-23, row |F| 8.8e-29, 38 min, 2.78 GB,
Delta shift -1.35e-21. D 3.425 M 256 stored |F| 1.3e-29, 457 steps, 4 threads 387 s per call.
- Start |F| of the renoded, resampled state: 1e-11 (1e-13 .. 1e-8).
- |F| after call 1 of pass 1: 1e-22 (1e-25 .. 1e-17). P(below 1e-20) 0.90 (pilot passes).
- Row |F| 1e-28 (1e-29 .. 1e-25); P(converged at accept 1e-25) 0.90.
- Wall: 40 min (30 .. 70) with 10 threads beside kf_step's 8 (load 20 of 20 threads).
- Peak RSS 2.8 GB (2.3 .. 3.5).
- Delta(320) - Delta(256): size 1e-21 (1e-24 .. 1e-18); P(negative) 0.70 (D 3.4: -1.35e-21, D 3.35: -5.2e-21).
