# I1159-dh370/perron_audit: dual-run audit of detla.perron_mid before and after the review fixes (#1159)

Machine: dh370. `dual_perron.py` runs a step of the certified code with the fixed `perron_mid` (commit d89193df) and, on every call
of `la.perron_vector`, also runs F3's `perron_mid` (commit 2ab9d5f4, repeated squaring without the minimum of 150 squarings) on the same
matrix and compares the float64 vectors bit for bit. `dual_jobs.sh` lists the eight jobs; `<job>.json` has the statistics (calls,
bit_identical, differ, max and min entry, smallest component). Result: 125 calls, 125 bit-identical, 0 differ, 0 raised.
