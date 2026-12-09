# Pilot 2: D 4.25 at M 96 with --kc=80 --ks=200 and D 4.0's 11 nodes; written 2026-12-09 20:10 UTC, before the run

t5's control on its machine (4 threads, main's kernel): same options converged, |F| 4.1e-30, 76 s, Delta 3.3982728527670973, change from M 64 -8.2e-11. Pilot 1's failure is reproduced there as is, and with kc/ks alone it still fails (start |F| 2.4e-6).
Code: main d43e1ef53 (Python only; hp/src and Cargo.toml unchanged since b99932915, so the build of 19:57 UTC is the same kernel). tools/lowd_lift.sh edit (ordered): "--no_dtau_timing)" to "--no_dtau_timing $LIFT_ARGS)" (the original kept as tools/lowd_lift.sh.orig); run_pilot2.sh exports LIFT_ARGS. Pilot 1's files moved to out/pilot1_*; claim/D4.25 cleared.

## Predictions
- Converges, final |F| below 1e-25 (t5's 4.1e-30 as a guide), 'failed' absent.
- Delta hi equal to 3.3982728527670973 (pass bar: within 1e-20 of it; the reference gives hi only, so I can check hi to 1 ulp and give lo; t5's lo unknown to me). Change from M 64 (3.3982728528492485): about -8.2e-11, between -8.3e-11 and -8.1e-11.
- Wall for the lift: 60 to 100 s at THREADS 6 (t5: 76 s at 4 threads, the macm3 ran 1.6-2.2x D 4.0's walls at 4 threads earlier; 6 threads against 4 may or may not help). Peak RSS below 1.5 GB.
