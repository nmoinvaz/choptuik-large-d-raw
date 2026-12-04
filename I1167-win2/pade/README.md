# I1167-win2/pade: pade_twin_peak.py's barrier in double-double, and the peak stage's output on win2 (t5's order of 4 Dec 2026, #1167)

Machine: win2 (Windows 11, x86-64), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1167. Branch `wip/pade-duals` of
choptuik-large-d (3 commits from origin/main 0e744d5c; head 61639afd, not merged, no PR). venv-i1167fa: Python 3.14.10, numpy 2.5.4, mpmath 1.3.0,
multidouble 6.7.0, scipy 1.18.1.

What changed: `ipm` runs the log-barrier in double-double (class `Barrier`: multidouble's `dd_matmul`, `dd_matvec`, `DDLu` and elementwise
`add/sub/mul/div`) on the exact products G T and H T. Each stage is centred to a Newton decrement of at most 1e-24. The duals
lam_j = 2 (u_j + i v_j) / (t D1_j) are formed in double-double and passed to `lower_bound` as mp numbers; the final twin x is the
double-double T xi as mp numbers. The selftest gains a fourth check (the whitening basis T's entries moved by 1e-16 relative must change P_lo and P_hi by at
most 1e-12) and the mutation `f64data` (the barrier's data rounded to float64) that must fail it.

- `selftest/`: `selftest_clean.txt` (exit 0) and `selftest_radius.txt`, `_noproj.txt`, `_dual.txt`, `_f64data.txt` (each exit 1; the last line of each file is the verdict).
  The clean run's margins: separable 3.3e-10, Chebyshev 3.3e-11, 8-term bracket 3.3e-6, the moved basis changes P_lo by 1.1e-16 and P_hi by 0;
  with `f64data` P_lo moves by 7.2e-6.
- `tilt/new_barrier.txt`, `tilt/old_f64_barrier.txt` (`tools/tilt_test.py DIR sep|chord`): the separable and the 8-term problem solved four times with T's entries
  moved by 1e-16 relative. New code: P_lo changes by at most 4.4e-16, P_hi by 0. The barrier of origin/main (float64): P_lo by 2.5e-6, P_hi by 4.5e-10 (the 8-term
  problem; its P_lo is 3.34891 against 3.34953 with the double-double barrier).
- `new_default/`, `new_haswell/`: `pade_twin_peak.py peak` with OpenBLAS's default kernel and `OPENBLAS_CORETYPE=Haswell`: `peak.txt` (the log, exit 0, 1540 s and 1539 s),
  `peak_plants.json`. `equal_default_haswell.txt`: the two JSON files are equal apart from the `seconds` fields (36 of 2808 floats differ, all timings).
  `compare_default_vs_haswell.txt`: the listing. All 36 optimizations centre every stage (396 stages, none "not centred").
- `new_scale/`: `peak --mutate=scale`: P/P_own 0.691-0.697, P0 fails at every n and node, exit 1 (97 s).
- `old_f64_barrier/`: the same stage with the code before this branch (float64 barrier, Newton solve in double-double): `compare_new_vs_old.txt` lists the differences.
  The optimization times are 1072 s (new) against 1003 s (old).
- `second_table_new.txt`: the second table of notes/PADE_FAR_END.md 9.5 from `new_default/peak_plants.json` (`tools/compare_peak.py`), P_gap from 2.2e-7 to 6.8e-3,
  P0 0.922-0.929, rho(n 31) 1.449-1.816, chi at 250 digits at most 0.999999999.

- `ci/`: the pade_twin_peak step of Bits run 47347534793 (head 5b2ad7ca) and 47349915433 (head 61639afd), the selftest lines and the last three lines of each mutation, per OS.
  The three planted-problem lines of the clean selftest are the same on ubuntu, macOS and Windows (same md5); the moved-basis line changes P_lo by 0 to 4.4e-16.
  The `f64data` run fails on all three, with P_lo moving by 8.2e-8 and 5.9e-6 (ubuntu, runs 1 and 2), 3.1e-6 (macOS), 3.3e-6 (Windows).
- `compare_*.txt`, `tools/compare_peak.py`, `tools/compare_control.py`: the criterion written before the Mac run (P_lo, P_hi, tau_ipm and chi_check within 1e-12 relative, every
  gap within 1e-13 absolute, `seconds` not compared; exit 1 otherwise): default against Haswell passes, against the float64-barrier output fails (172 fields), and a copy with one
  P_lo moved by 2e-9 fails (`compare_control_planted.txt`).
- `comment.md`: the #1167 post.

Not done: the macOS comparison (t5 runs it: `pade_twin_peak.py peak OUT` and `compare_peak.py` or a diff of `peak_plants.json` apart from `seconds`).
