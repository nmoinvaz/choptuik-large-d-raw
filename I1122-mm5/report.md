Builds (mm5, default profile: fat LTO, one codegen unit, 4 jobs, nice 10)

| variant | wall | peak RSS, largest process (`time -l`) | sampled tree peak (10 s) | isa | exit |
|---|---:|---:|---:|---|---|
| baseline (fastmul7 record) | 2035.12 s (33.9 min) | 20.65 GB | 19.59 GB | neon | 0 |
| A | 953.65 s (15.9 min) | 7.96 GB | 5.95 GB | neon | exit 0 |
| B | 1029.92 s (17.2 min) | 11.21 GB | 11.12 GB | neon | exit 0 |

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

Pass 1 (kernels alternate per state and round): runtime, 4 threads; ratios are variant / baseline of the pooled medians (bar 1.05)

| state | call | base median | A median | A / base | B median | B / base | base min | A min | B min | rounds | verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| release_ls_h31_D1291.0 | qd residual_s | 3.137 | 2.956 | 0.942 | 2.993 | 0.954 | 2.711 | 2.850 | 2.860 | 2/2/2 | OK |
| release_ls_h31_D1291.0 | od residual_s | 14.512 | 14.482 | 0.998 | 14.436 | 0.995 | 12.844 | 12.510 | 13.174 | 2/2/2 | OK |
| release_ls_h31_D1291.0 | qd J horizon rows, 6 columns | 17.214 | 17.565 | 1.020 | 17.781 | 1.033 | 16.778 | 16.479 | 16.391 | 2/2/2 | OK |
| release_ls_h31_D1291.0 | dd J horizon rows, 6 columns | 10.332 | 10.068 | 0.974 | 10.406 | 1.007 | 9.432 | 9.476 | 9.415 | 2/2/2 | OK |
| release_ls_h23_D6666.0 | qd residual_s | 14.251 | 14.100 | 0.989 | 16.956 | 1.190 | 12.962 | 13.584 | 13.298 | 2/2/2 | BAD |
| release_ls_h23_D6666.0 | od residual_s | 56.545 | 56.584 | 1.001 | 64.062 | 1.133 | 50.307 | 47.311 | 49.508 | 2/2/2 | BAD |

| kernel | processes | 1-min load, min to max | D 20000 campaign cpu %, min to max | its RSS GB, min to max |
|---|---:|---|---|---|
| base | 4 | 7.2 to 12.4 | 188 to 599 | 4.3 to 4.5 |
| A | 4 | 8.8 to 12.4 | 224 to 1485 | 4.3 to 4.4 |
| B | 4 | 4.7 to 12.0 | 0 to 831 | 0.0 to 4.4 |

Worst ratio: 1.190

Pass 1 (kernels alternate per state and round): per round (each kernel's median of 5 calls, ratio to the same round's baseline)

| state | call | round | base median | A median | A / base | B median | B / base | load at base, A, B |
|---|---|---:|---:|---:|---:|---:|---:|---|
| h23_D6666.0000.npz | od residual_s | 1 | 57.008 | 56.738 | 0.995 | 56.297 | 0.988 | 12.4/7.3/7.2 |
| h23_D6666.0000.npz | od residual_s | 2 | 56.081 | 54.274 | 0.968 | 77.990 | 1.391 | 8.9/4.7/21.1 |
| h23_D6666.0000.npz | qd residual_s | 1 | 14.332 | 14.065 | 0.981 | 13.527 | 0.944 | 8.2/7.8/7.6 |
| h23_D6666.0000.npz | qd residual_s | 2 | 14.061 | 14.402 | 1.024 | 19.662 | 1.398 | 10.3/8.0/19.8 |
| h31_D1291.0000.npz | dd J horizon rows, 6 columns | 1 | 10.677 | 10.123 | 0.948 | 9.770 | 0.915 | 12.4/10.4/10.6 |
| h31_D1291.0000.npz | dd J horizon rows, 6 columns | 2 | 9.740 | 10.012 | 1.028 | 11.162 | 1.146 | 11.9/8.8/12.0 |
| h31_D1291.0000.npz | od residual_s | 1 | 14.355 | 13.689 | 0.954 | 14.678 | 1.022 | 8.4/10.7/9.6 |
| h31_D1291.0000.npz | od residual_s | 2 | 14.669 | 15.089 | 1.029 | 14.384 | 0.981 | 10.8/11.7/3.8 |
| h31_D1291.0000.npz | qd J horizon rows, 6 columns | 1 | 16.860 | 17.236 | 1.022 | 17.652 | 1.047 | 11.0/10.2/10.5 |
| h31_D1291.0000.npz | qd J horizon rows, 6 columns | 2 | 17.443 | 18.007 | 1.032 | 18.448 | 1.058 | 8.6/8.3/7.0 |
| h31_D1291.0000.npz | qd residual_s | 1 | 3.237 | 3.082 | 0.952 | 2.916 | 0.901 | 11.0/12.4/6.6 |
| h31_D1291.0000.npz | qd residual_s | 2 | 2.935 | 2.903 | 0.989 | 3.008 | 1.025 | 7.6/8.1/4.4 |

Pass 2, D 6666 only (kernels alternate per call): runtime, 4 threads; ratios are variant / baseline of the pooled medians (bar 1.05)

| state | call | base median | A median | A / base | B median | B / base | base min | A min | B min | rounds | verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| release_ls_h23_D6666.0 | qd residual_s | 20.084 | 22.234 | 1.107 | 19.662 | 0.979 | 18.759 | 18.819 | 14.982 | 3/3/3 | BAD |
| release_ls_h23_D6666.0 | od residual_s | 79.107 | 79.406 | 1.004 | 77.442 | 0.979 | 67.847 | 71.149 | 51.089 | 3/3/3 | OK |

| kernel | processes | 1-min load, min to max | D 20000 campaign cpu %, min to max | its RSS GB, min to max |
|---|---:|---|---|---|
| base | 6 | 15.1 to 22.4 | 1227 to 1581 | 2.1 to 31.3 |
| A | 6 | 20.2 to 25.5 | 1544 to 1584 | 2.1 to 32.6 |
| B | 6 | 20.8 to 24.5 | 1177 to 1579 | 2.1 to 31.4 |

Worst ratio: 1.107

Pass 2, D 6666 only (kernels alternate per call): per round (each kernel's median of 5 calls, ratio to the same round's baseline)

| state | call | round | base median | A median | A / base | B median | B / base | load at base, A, B |
|---|---|---:|---:|---:|---:|---:|---:|---|
| h23_D6666.0000.npz | od residual_s | 1 | 85.168 | 77.340 | 0.908 | 68.119 | 0.800 | 20.9/24.5/17.8 |
| h23_D6666.0000.npz | od residual_s | 2 | 74.455 | 84.895 | 1.140 | 77.870 | 1.046 | 25.5/20.9/21.7 |
| h23_D6666.0000.npz | od residual_s | 3 | 79.107 | 73.011 | 0.923 | 84.446 | 1.067 | 23.5/21.7/21.2 |
| h23_D6666.0000.npz | qd residual_s | 1 | 20.084 | 22.234 | 1.107 | 22.696 | 1.130 | 20.2/20.8/21.7 |
| h23_D6666.0000.npz | qd residual_s | 2 | 19.845 | 19.787 | 0.997 | 19.658 | 0.991 | 22.4/21.7/22.4 |
| h23_D6666.0000.npz | qd residual_s | 3 | 23.348 | 22.986 | 0.984 | 15.892 | 0.681 | 22.0/21.3/15.1 |

Pass 3, D 1291 only (kernels alternate per call): runtime, 4 threads; ratios are variant / baseline of the pooled medians (bar 1.05)

| state | call | base median | A median | A / base | B median | B / base | base min | A min | B min | rounds | verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| release_ls_h31_D1291.0 | qd J horizon rows, 6 columns | 27.576 | 28.049 | 1.017 | 27.645 | 1.003 | 24.002 | 24.418 | 24.156 | 3/3/3 | OK |
| release_ls_h31_D1291.0 | dd J horizon rows, 6 columns | 19.632 | 19.910 | 1.014 | 20.037 | 1.021 | 12.618 | 13.129 | 13.887 | 3/3/3 | OK |
| release_ls_h31_D1291.0 | qd residual_s | 4.758 | 4.572 | 0.961 | 4.471 | 0.940 | 4.247 | 3.684 | 3.102 | 3/3/3 | OK |
| release_ls_h31_D1291.0 | od residual_s | 18.801 | 15.868 | 0.844 | 17.122 | 0.911 | 13.361 | 13.217 | 13.923 | 3/3/3 | OK |

| kernel | processes | 1-min load, min to max | D 20000 campaign cpu %, min to max | its RSS GB, min to max |
|---|---:|---|---|---|
| base | 12 | 17.9 to 28.0 | 654 to 1596 | 4.2 to 31.1 |
| A | 12 | 10.6 to 31.2 | 576 to 1582 | 3.9 to 31.0 |
| B | 12 | 11.8 to 30.3 | 627 to 1565 | 3.8 to 31.0 |

Worst ratio: 1.021

Pass 3, D 1291 only (kernels alternate per call): per round (each kernel's median of 5 calls, ratio to the same round's baseline)

| state | call | round | base median | A median | A / base | B median | B / base | load at base, A, B |
|---|---|---:|---:|---:|---:|---:|---:|---|
| h31_D1291.0000.npz | dd J horizon rows, 6 columns | 1 | 20.121 | 20.803 | 1.034 | 20.037 | 0.996 | 26.2/29.8/27.4 |
| h31_D1291.0000.npz | dd J horizon rows, 6 columns | 2 | 12.716 | 13.656 | 1.074 | 14.080 | 1.107 | 26.2/27.1/27.6 |
| h31_D1291.0000.npz | dd J horizon rows, 6 columns | 3 | 20.190 | 19.910 | 0.986 | 21.232 | 1.052 | 26.8/30.3/26.6 |
| h31_D1291.0000.npz | od residual_s | 1 | 14.979 | 15.275 | 1.020 | 17.122 | 1.143 | 10.6/11.8/20.7 |
| h31_D1291.0000.npz | od residual_s | 2 | 20.905 | 20.803 | 0.995 | 20.931 | 1.001 | 21.8/20.4/19.9 |
| h31_D1291.0000.npz | od residual_s | 3 | 19.024 | 15.656 | 0.823 | 14.242 | 0.749 | 19.0/14.8/9.7 |
| h31_D1291.0000.npz | qd J horizon rows, 6 columns | 1 | 27.874 | 28.189 | 1.011 | 27.677 | 0.993 | 31.2/29.4/26.9 |
| h31_D1291.0000.npz | qd J horizon rows, 6 columns | 2 | 24.042 | 24.508 | 1.019 | 24.202 | 1.007 | 25.0/27.5/26.3 |
| h31_D1291.0000.npz | qd J horizon rows, 6 columns | 3 | 27.576 | 28.049 | 1.017 | 27.792 | 1.008 | 27.8/29.3/28.0 |
| h31_D1291.0000.npz | qd residual_s | 1 | 4.757 | 3.863 | 0.812 | 3.563 | 0.749 | 22.3/19.6/17.9 |
| h31_D1291.0000.npz | qd residual_s | 2 | 4.516 | 4.572 | 1.013 | 4.682 | 1.037 | 24.9/23.2/21.9 |
| h31_D1291.0000.npz | qd residual_s | 3 | 4.994 | 4.889 | 0.979 | 4.535 | 0.908 | 25.2/24.1/22.7 |
