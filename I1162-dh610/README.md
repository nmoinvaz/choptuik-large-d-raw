# I1162-dh610: D 20000 h13 stage from the extrapolated start P

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1162

tailP/: release_ls h13 from I1163-mm5/stageA/P20000.npz with the stored D 20000 NK tail flags and the T start preconditioner; far-point hp choptuik-nk 16166226 with site_A610 (the D 32000 far point own kernel), 6 threads, MemoryMax 20G.
- `tailP/`: the h13 stage from P, outer 0 target converged, then inner steps |F| 1.49e-11 -> 2.58e-22 -> 1.33e-22 (lam 0.5) -> 1.29e-22 (lam 0.03125, |dz| growing); stopped by its timeout (`job_rc.log`: rc 124 at 22:29 UTC, 2026-12-04), not converged.
