# I1169-dh170/m48o: the M 48 octo-double jets of the stored inputs, and the 6.8.0 and 6.4.0 qd jets scored against them

Machine: dh170 (Linux x86-64, AVX2 i7-7700, glibc 2.44). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (t5's order B, 4 Dec 2026).

A throwaway build of the bump (hp c93191b2, multidouble 6.8.0) with one change in `hp/src/python.rs` (`m48o.patch`): `Solver.residual_jet_o`
also instantiated at M 48, for 8 and 20 coefficients. It is not on any branch. The qd jet of this build at M 48 equals the bump build's bit for
bit (nout 8 and 20, checked by `../bump/jetsize/jet_size.py`).

- `prereg.txt`: the scoring rule, written at 16:12 UTC before the build had finished and before any M 48 octo jet existed.
- `run_m48o.sh`, `build.log`, `mem.log`: the build (unit `i1169m48o`, low-memory recipe, MemoryMax 20G, timeout 60 min): 19:54, 8.21 GB cgroup peak.
- `run_dump48.sh`, `dump48.log`, `jets_o48.npz`: the dump (unit `i1169o48`), `../bump/jetsize/jet_dump_o48.py`. Keys `od_48_8`, `od_48_20` (octo-double, eight parts), `qd_48_8`, `qd_48_20` (this build's qd jet), `hpkernel` (the module path). 73 s and 425 s for the octo jets.
- `exit_codes.txt`: build 0, unpack 0, dump48 0.
- Scoring: `../bump/jetsize/jet_size_table_m48.txt` (all sections, controls), `m48_orders.txt` (per order), `m48_where.txt` (where the largest errors sit); scripts `jet_size.py`, `m48_orders.py`, `m48_where.py` beside them.

Result: neither build meets the bar 2^-200 s_k at M 48. 6.8.0 reads 3.2e6 u s_k (nout 8) and 3.9e7 (nout 20) under the order-0 rule, 6.4.0 reads 1.2e8 and 1.2e9. 6.8.0 is closer at every order k >= 1 and on more entries.
The truth at M 48 comes from this one build only (no second octo build at M 48 to compare, unlike M 32 where the two builds agree to 2^-422 s_k).
