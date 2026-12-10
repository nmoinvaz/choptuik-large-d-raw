# I1238-mac: the lu reference of multidouble 7.2.0 and the size of its octo-double differences from 6.10.0

Machine: the coordinator's Mac (macOS 27, Apple M5, NEON build), 2026-12-10. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1238

Both builds are native release builds of hp on this Mac (`hp/build.sh`): branch wip/multi-crates-md7 at 261e7da92
(multidouble 7.2.0, multishoot 7.0.0, multisolver 0.5.0; PR #1240) and main's bb4d3fbb8 (multidouble 6.10.0, multisolver
0.3.3, multishoot 5.3.2). Inputs: `I1169-dh170/jets_md680/jets_md680.json`, the inputs of every lu reference.

- `lu/`: `highm_check.py lu --inputs=<jets_md680.json> --save=lu_md720.json` on 261e7da92 (rc 0, 31 hashes), and its
  control `--compare=lu_md720.json --mutate=norefine`, which must fail: rc 1, 16 of 20 outputs differ (`control.log`).
  `lu_md720.json` is the reference for lu checks of builds on multidouble 7.2.0 and later.
- `size/`: both builds run with `--arrays` (each output's parts; the npz files are 104 MB each and are not stored), and
  `lu_size.py` sizes each output's difference. Every quad-double and double-double output is bit-identical. The 5
  octo-double outputs at M 32 that differ from the stored lu reference (dh170's #1238 part 2 and this Mac alike) differ
  by at most 6.7e-128 of the output's largest part (normwise, olu_delta) and 3.2e-124 elementwise (newton_o_dz): normwise
  3.4e-129 to 6.7e-128, about one unit of the octo-double's 424-bit significand (2^-424 is 2.3e-128): the octo-double
  LU's rounding. The pivots (newton_o_piv) are bit-identical.
