# I1169-dh170/jets_md680: the jets reference of `highm_check.py jets` for multidouble 6.8.0

Machine: dh170 (Linux x86-64, AVX2 i7-7700, glibc 2.44). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (t5's order, 4 Dec 2026).

The old reference, `anm-mac/jets_inputs/jets_inputs.json` (multidouble 6.4.0, made on macOS), stays where it is. This is the new one beside it, in this task's folder.

- `jets_md680.json`, `jets_md680_inputs.npz`: the reference. `run_md680.sh` made it with `highm_check.py jets --compare=<old file> --save=<new file>` on the bump build (hp c93191b2, multidouble 6.8.0, `versions.txt`), so it runs on the old file's plans and inputs. Its plans equal the old file's, and the inputs file is byte for byte the old one (sha256 `a68ea5746c8de64f...`). The hashes: 20 of 28 equal the old file's, 8 differ. They are all qd jets: M 32 part 3 at nout 8 and 20, M 48 parts 1 to 3 at nout 8 and 20. The dd jets (every M) and the other qd parts are unchanged. The `inputs` entry at M 32 is dh170's own numpy resample (`a0c329b2...`, the old file's `710ec990...` is the Mac's); the comparison uses the stored input, so this line only prints "DIFFERENT" on a machine whose resample differs.
- `save.log`, `compare.log`, `compare_mutate_kappa.log`, `exit_codes.txt`: the save (exit 0), the new file against the build (PASS, 28 of 28 bit-identical, exit 0) and its control `--mutate=kappa` (FAIL, 28 of 28 differ, exit 1). The old file against the same build is `../bump/bits_jets.log`: 8 of 28 differ, exit 1.

What the 8 differences are, from `../bump/jetsize/` and `../m48o/` (units: a qd ulp is 2^(floor(log2|x|) - 211) per entry, u s_k = 2^-212 x the largest entry of the same jet order, the bar is 2^-200 s_k = 4096 u s_k; the quoted maxima are exact maxima over all entries, not a spread or an enclosure):

| M | nout | 6.8.0, u s_k | 6.4.0, u s_k | bar met |
|---|---|---|---|---|
| 32 | 8 | 797.9 | 1.09e4 | 6.8.0 yes, 6.4.0 no |
| 32 | 20 | 1447 | 2.62e4 | 6.8.0 yes, 6.4.0 no |
| 48 | 8 | 3.22e6 | 1.21e8 | neither |
| 48 | 20 | 3.95e7 | 1.21e9 | neither |

- M 32: the truth is the octo-double jet of two builds (6.4.0 and 6.8.0), which agree to 2^-422 s_k. The new qd jets meet the bar, the old ones miss it.
- M 48: the truth is one build's octo-double jet (`../m48o/`: a throwaway build of the bump with the octo kernel instantiated at M 48); there is no second build to agree with it. Neither qd jet meets the bar, and 6.8.0 is closer at every order k >= 1 (by 1.3 to 5.3 bits). Order 0 uses a rule written before the data (`../m48o/prereg.txt`: scaled by max(s_0, s_1), since F_0 is a converged residual), and meets the bar in both builds; the plain reading does not, in either (about 2^96 over).
- The M 48 errors above 1e4 u s_k lie in entries 1792 to 2463 of 2689 (orders 1 and 5, `../bump/jetsize/m48_where.txt`); the median error is 0. Which quantity those entries are is not established.
- The cause is likely multidouble 6.5.0's Ozaki II products (`DMat::apply` on quad and octo lanes, the blocked quad and octo LU), read from the release's changes. It was not bisected.
- A scale: even 2^30 u s_k is 2^-182, 1.6e-55, relative, far below the far points' 1e-25 Delta bar. This file decides what the reference is, not a physics result.

Not covered by the file: the LU paths (`newton_o`, `olu_solve`, the qd Newton) change bits in 6.8.0 as well and have no stored reference. `check_numbers.py` does not read this folder.
