Builds (macbook-air-m3, default profile: fat LTO, one codegen unit, 4 jobs, nice 10, target-cpu=native)

| variant | wall | peak RSS, largest process (`time -l`) | sampled tree peak (10 s) | isa | exit |
|---|---:|---:|---:|---|---|
| base | 1941.61 s (32.4 min) | 11.47 GB | 11.09 GB | neon | exit 0 |
| A | 612.04 s (10.2 min) | 9.42 GB | 9.44 GB | neon | exit 0 |
| B | 601.98 s (10.0 min) | 10.23 GB | 9.97 GB | neon | exit 0 |

Same-machine hashes (sha256 prefixes)

D1291

| call | base | A | B | verdict |
|---|---|---|---|---|
| qd residual_s | 8b96ce6e1f65792b | 8b96ce6e1f65792b | 8b96ce6e1f65792b | EQUAL |
| od residual_s | a03dfcdf33a7d178 | a03dfcdf33a7d178 | a03dfcdf33a7d178 | EQUAL |
| qd jacobian_s | 8f8a14fdfb12fe48 | 8f8a14fdfb12fe48 | 8f8a14fdfb12fe48 | EQUAL |
| control: one ulp in the input changes the hash | True | True | True | |

D6666

| call | base | A | B | verdict |
|---|---|---|---|---|
| qd residual_s | 26cb9173f50471b6 | 26cb9173f50471b6 | 26cb9173f50471b6 | EQUAL |
| od residual_s | 1ba6edc5af44b1d3 | 1ba6edc5af44b1d3 | 1ba6edc5af44b1d3 | EQUAL |
| qd J horizon rows, 6 columns | 30deccc80b8279b3 | 30deccc80b8279b3 | 30deccc80b8279b3 | EQUAL |
| dd J horizon rows, 6 columns | 1aa96f27f205755d | 1aa96f27f205755d | 1aa96f27f205755d | EQUAL |
| control: one ulp in the input changes the hash | True | True | True | |

Hash differences: 0

Octo-double lines and series by order

| state | lines | A equals base | B equals base | verdict |
|---|---:|---|---|---|
| ST | 12 | equal | equal | EQUAL |
| ST2 | 12 | equal | equal | EQUAL |
| control: `--mutate_dz 1` on base | 12 | differs from base ST in 1 lines | | FIRED |
| series by order, base | | PASS: 6 of 6 orders the same bits, 6 of 6 with the hook; controls fire | | exit 0 |
| series by order, A | | PASS: 6 of 6 orders the same bits, 6 of 6 with the hook; controls fire | | exit 0 |
| series by order, B | | PASS: 6 of 6 orders the same bits, 6 of 6 with the hook; controls fire | | exit 0 |

Octo line differences: 0

Runtime, 4 threads, pooled medians over rounds, variant / baseline (bar 1.05)

| state | call | base median | A median | A / base | B median | B / base | base min | A min | B min | rounds | verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| h31_D1291.0000.npz | qd residual_s | 3.389 | 3.246 | 0.958 | 3.328 | 0.982 | 3.150 | 3.076 | 3.107 | 3/3/3 | OK |
| h31_D1291.0000.npz | od residual_s | 16.037 | 16.092 | 1.003 | 16.103 | 1.004 | 15.881 | 14.602 | 14.571 | 3/3/3 | OK |
| h31_D1291.0000.npz | qd J horizon rows, 6 columns | 23.337 | 23.724 | 1.017 | 23.601 | 1.011 | 22.712 | 23.139 | 23.093 | 3/3/3 | OK |
| h31_D1291.0000.npz | dd J horizon rows, 6 columns | 16.485 | 17.157 | 1.041 | 17.101 | 1.037 | 12.925 | 16.332 | 16.357 | 3/3/3 | OK |
| h23_D6666.0000.npz | qd residual_s | 16.561 | 16.221 | 0.979 | 16.884 | 1.020 | 15.474 | 15.328 | 15.787 | 3/3/3 | OK |
| h23_D6666.0000.npz | od residual_s | 81.070 | 65.652 | 0.810 | 66.008 | 0.814 | 64.298 | 60.331 | 60.171 | 3/3/3 | OK |

Worst ratio: 1.041

Steady rounds only (no kernel's round median above 1.3 times its own best round), variant / baseline (bar 1.05)

| state | call | steady rounds | A / base per steady round | B / base per steady round | verdict |
|---|---|---|---|---|---|
| h23_D6666.0000.npz | od residual_s | 1 of 3 | 0.934 | 1.003 | OK |
| h23_D6666.0000.npz | qd residual_s | 1, 2 of 3 | 0.966 0.958 | 0.994 1.003 | OK |
| h31_D1291.0000.npz | dd J horizon rows, 6 columns | 1, 2 of 3 | 1.009 1.006 | 1.019 1.002 | OK |
| h31_D1291.0000.npz | od residual_s | 1, 2 of 3 | 1.005 1.006 | 0.922 1.001 | OK |
| h31_D1291.0000.npz | qd J horizon rows, 6 columns | 1, 2 of 3 | 1.016 1.016 | 1.017 1.007 | OK |
| h31_D1291.0000.npz | qd residual_s | 1, 2 of 3 | 0.964 1.024 | 0.976 1.038 | OK |

Worst steady ratio: 1.038
Disturbed call-rounds (median above 1.3 times the kernel's best round): base 4 of 18, A 1 of 18, B 6 of 18

Per round (each kernel's median of 5 calls, ratio to the same round's baseline)

| state | call | round | base median | A median | A / base | B median | B / base | load at base, A, B |
|---|---|---:|---:|---:|---:|---:|---:|---|
| h23_D6666.0000.npz | od residual_s | 1 | 65.621 | 61.299 | 0.934 | 65.830 | 1.003 | 3.6/3.6/3.3 |
| h23_D6666.0000.npz | od residual_s | 2 | 175.323 | 60.849 | 0.347 | 65.620 | 0.374 | 4.4/4.4/3.3 |
| h23_D6666.0000.npz | od residual_s | 3 | 81.070 | 66.602 | 0.822 | 173.860 | 2.145 | 7.1/3.9/3.8 |
| h23_D6666.0000.npz | qd residual_s | 1 | 16.794 | 16.221 | 0.966 | 16.693 | 0.994 | 4.0/3.6/3.6 |
| h23_D6666.0000.npz | qd residual_s | 2 | 16.598 | 15.903 | 0.958 | 16.643 | 1.003 | 3.6/3.8/4.1 |
| h23_D6666.0000.npz | qd residual_s | 3 | 16.273 | 16.375 | 1.006 | 49.831 | 3.062 | 3.8/4.3/5.6 |
| h31_D1291.0000.npz | dd J horizon rows, 6 columns | 1 | 16.635 | 16.788 | 1.009 | 16.951 | 1.019 | 4.7/4.7/4.7 |
| h31_D1291.0000.npz | dd J horizon rows, 6 columns | 2 | 16.951 | 17.059 | 1.006 | 16.990 | 1.002 | 4.8/9.3/4.6 |
| h31_D1291.0000.npz | dd J horizon rows, 6 columns | 3 | 13.326 | 20.824 | 1.563 | 42.964 | 3.224 | 6.2/5.1/6.1 |
| h31_D1291.0000.npz | od residual_s | 1 | 15.984 | 16.066 | 1.005 | 14.732 | 0.922 | 3.1/2.9/3.6 |
| h31_D1291.0000.npz | od residual_s | 2 | 16.006 | 16.103 | 1.006 | 16.018 | 1.001 | 3.4/3.5/3.1 |
| h31_D1291.0000.npz | od residual_s | 3 | 39.470 | 16.118 | 0.408 | 39.589 | 1.003 | 3.6/3.2/3.1 |
| h31_D1291.0000.npz | qd J horizon rows, 6 columns | 1 | 23.156 | 23.527 | 1.016 | 23.542 | 1.017 | 4.6/4.7/4.8 |
| h31_D1291.0000.npz | qd J horizon rows, 6 columns | 2 | 23.337 | 23.705 | 1.016 | 23.493 | 1.007 | 4.7/4.5/4.8 |
| h31_D1291.0000.npz | qd J horizon rows, 6 columns | 3 | 69.037 | 38.310 | 0.555 | 69.060 | 1.000 | 11.8/5.5/14.0 |
| h31_D1291.0000.npz | qd residual_s | 1 | 3.368 | 3.246 | 0.964 | 3.286 | 0.976 | 1.8/2.8/2.2 |
| h31_D1291.0000.npz | qd residual_s | 2 | 3.174 | 3.251 | 1.024 | 3.296 | 1.038 | 2.1/2.1/2.5 |
| h31_D1291.0000.npz | qd residual_s | 3 | 9.348 | 3.246 | 0.347 | 9.101 | 0.974 | 3.0/2.3/3.5 |

The machine at the start of each process

| kernel | processes | quiet gate timed out | 1-min load, min to max | CPU idle %, min to max | pressure, max | CPU_Speed_Limit, min |
|---|---:|---:|---|---|---:|---:|
| base | 6 | 0 | 1.78 to 1.99 | 85.9 to 88.7 | 1 | 100 |
| A | 6 | 0 | 1.78 to 1.91 | 85.7 to 87.7 | 1 | 100 |
| B | 6 | 0 | 1.79 to 1.97 | 85.9 to 88.6 | 1 | 100 |
