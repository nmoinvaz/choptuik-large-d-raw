# I1164-dh170/pilot: the lemma 6a pilot's B on four BLAS kernels and SIMD levels, before and after det_ivp

Machine: dh170 (x86-64 Linux, python 3.14.10, numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0, FLINT 3.6.0,
mpmath 1.3.0 with the Python backend). Only this machine was run. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1164.
Branch `wip/i1164`: the code is 51203f51 (`det_ivp.py`, `lemma6_jump_M.pilot_start`), the regenerated records 5f1dc10d.

Command, from `solver/proof`, one BLAS thread, `nice -n 10`:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LOHNER_ORDER=24 [ENV] python3 lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.2 \
        --rho=0.2 --save-B=B.json --json=x.json > log

| folder | code | ENV | B hash (`det_ivp.py --hash`, "sec" dropped) |
|---|---|---|---|
| `old/` | `lemma6_jump_M.py` before 51203f51 (scipy DOP853 over `NP.rhs`) | `OPENBLAS_CORETYPE=Haswell` | be85c96542270205 (= the stored dh370 B) |
| `old/` | same | `OPENBLAS_CORETYPE=Nehalem` | 982bbf4fef3bc0d7 |
| `old/` | same | `OPENBLAS_CORETYPE=Sandybridge` | 465bdb85f48b0903 |
| `new/` | 51203f51 (det_ivp) | none | c25ff73cdb072f35 |
| `new/` | same | `OPENBLAS_CORETYPE=Nehalem` | c25ff73cdb072f35 |
| `new/` | same | `OPENBLAS_CORETYPE=Sandybridge` | c25ff73cdb072f35 |
| `new/` | same | `NPY_DISABLE_CPU_FEATURES=X86_V3` | c25ff73cdb072f35 |
| `regen/` | 51203f51 by `git archive` (the stored records of 5f1dc10d) | none | c25ff73cdb072f35 |

The `x_*.json` results hash 62ef849925f2c929 in all five new runs and differ among the three old ones. `old/` was started
before `lemma6_jump_M.py` was edited, so it ran the unedited file.

`checks/`: `selftest2.out` (`det_ivp.py --selftest`, planted faults), `platform2.out` (`det_ivp.py --platform`: flint mode
43696caf5e504c68 on all four, numpy mode four different values), `platform_planted.out` (START_HASH planted wrong: exit 1),
`mutations_M_new_B.json` (`mutations_M.py --only=jump_partial_M3,jump_coords_M3` with the new B in a scratch copy: both as
expected, coords rho_6a 8.711e-01 as stored), `cmpB.py` (leaf comparison of two B files), `nh.py`.

Old B against old B: all 364 leaves differ between any two kernels (median relative midpoint difference 4.7e-14 to 6.7e-14).
New B against the stored (old Haswell) B: 364 of 364 differ, median 3.7e-14. rho_6a: old path 0.03043281131 (Haswell),
0.03043280485 (Nehalem), 0.03043280632 (Sandybridge); new path 0.03043281016. The stored xi0.2 json before 5f1dc10d
(0.03043539712, 3014 s) came from older code than the stored B, so it is not a comparison for this change.
