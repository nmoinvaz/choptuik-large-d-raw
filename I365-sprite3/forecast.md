# forecast (written 2026-12-22 02:25 UTC)
- largeD_expand.py 4: under 15 min, orders 1-4 print; D_k has theta-derivatives of F up to 2k, S_k 2k-1.
- outer_derivatives.py (reads the order-3 output of largeD_expand): exit 0; --mutate=w0 and --mutate=claim exit 1.
- arc_weight.py, b2_pointwise.py: seconds, exit 0; mutations exit 1.
## score (02:32)
- largeD_expand.py 4: forecast <15 min, took 129 s. Right.
- all three scripts exit 0, mutations exit 1: as forecast. One mutation (w0) first crashed instead of failing; fixed.
