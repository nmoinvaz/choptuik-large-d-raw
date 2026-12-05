| control | state | steps | worst relative error at node 0.02 | bar | verdict |
|---|---|---|---|---|---|
| f64 chain along hp's plan, mutate=none | D 3.04 M 320 | 841 | 1.26e-13 | 1e-09 | pass |
| f64 chain along hp's plan, mutate=none | D 3.0425 M 320 | 1409 | 1.21e-13 | 1e-09 | pass |
| f64 chain along hp's plan, mutate=hflip | D 3.0425 M 320 | 1409 | 9.78e-02 | 1e-09 | fails (as a mutation must) |
| f64 chain along hp's plan, mutate=nh | D 3.0425 M 320 | 1409 | 4.85e-01 | 1e-09 | fails (as a mutation must) |
| f64 chain along hp's plan, mutate=nochart | D 3.0425 M 320 | 1409 | inf | 1e-09 | fails (as a mutation must) |
| f64 chain along hp's plan, mutate=noxs | D 3.0425 M 320 | 1409 | 7.30e-02 | 1e-09 | fails (as a mutation must) |
| f64 chain along hp's plan, mutate=wsum | D 3.0425 M 320 | 1409 | 2.62e-05 | 1e-09 | fails (as a mutation must) |
| f64 chain along hp's plan, mutate=none | D 3.0425 M 384 | 1512 | 1.48e-13 | 1e-09 | pass |
| dd chain (K 36) along hp's plan, mutate=none | D 3.04 M 320 | 841 | 2.38e-30 | 1e-20 | pass |
| dd chain (K 36) along hp's plan, mutate=nochart | D 3.04 M 320 | 841 | nan (non-finite) | 1e-20 | fails (as a mutation must) |
| dd chain (K 36) along hp's plan, mutate=none | D 3.0425 M 320 | 1409 | 2.71e-30 | 1e-20 | pass |
| dd chain (K 36) along hp's plan, mutate=none | D 3.0425 M 384 | 1512 | 2.36e-30 | 1e-20 | pass |
| DOP853 march in the designed warp (A 0.00145), mutate=none | D 3.045 M 320 | - | 2.76e-08 | 1.0e-06 | pass |
| DOP853 march in the designed warp (A 0.00145), mutate=none | D 3.045 M 384 | - | 1.06e-09 | 1.5e-07 | pass |
| DOP853 march in the designed warp (A 0.00145), mutate=nochart | D 3.045 M 384 | - | 4.46e-02 | 1.5e-07 | fails (as a mutation must) |
