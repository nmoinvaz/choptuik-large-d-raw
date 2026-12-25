# I361-second-full-dh610: the second program's certificate of solution 2 at D = infinity on x86, and its full-size comparison

Machine: dh610 (Fedora 45, i7-12700, 62 GB), 25 December 2026, run by t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361
Code: solver/inner_conv/{second_361_run.py, nk_second.py, review_second_dd.py}; python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4 (OpenBLAS), 5 BLAS threads.

- `polish.log`, `centre48_full.json`: the center made by `polish` from `centre48_ns.json` (raw folder I361-second-nk-mm5).
- `full.log`, `full.json`, `full.sh`, `full.rc`: `verify --dd` at the block (100, 81, 80), exit 0, Z 0.634530, 6120 s (sampler before the fix).
- `compare.log`, `compare.json`, `compare_columns.npz`, `cmp.sh`, `cmp.rc`, `forecast.md`: `review_second_dd.py compare` at the same block (main bb1c595f6),
  43 columns against a second DF in ball arithmetic, exit 0, 5598 s.
- `verify.log`, `verify.json`: `verify --dd` again from the kept inverse, with the sampler after the fix, exit 0.

The kept inverse (6.5 GB) is not stored. proof/A_all_second_nk.md section 8 and proof/A_all_second_nk_review.md section 3 quote these files.
