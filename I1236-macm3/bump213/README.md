# I1236-macm3/bump213: ARM Mac bit checks of hp's crate bump (multidouble 7.3.0, multishoot 7.1.0)

Machine: macm3 (MacBook Air M3, aarch64, 24 GB; terminal macbook-air-m3/t40). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1236
Order: t5, 2026-12-10 16:01 UTC. Code: branch deps/multi-crates-staircase, commit 213ce8e13 (worktree ~/Source/choptuik-i1236m3, venv ~/Source/venv-macm3-i1236, python 3.14, requirements.txt).
dh370 runs the same list on x86 Linux. References are read from the raw repository's origin/main (e80a0385a) in the worktree ~/Source/raw-i1236-read.

## Predictions (written 2026-12-10 16:02 UTC, before the build)

- Build (low-memory recipe, CARGO_PROFILE_RELEASE_STRIP=false, nice 10): about 10-30 min (the 2026-12-05 build of the same recipe took 8.4 min with cached crates; multidouble 7.3.0 and multishoot 7.1.0 are new downloads, so they compile too); peak tree RSS 8-10 GB.
- The installed multidouble package's direct_url.json names the commit 40c4a553280afedf3249f054368c90ba1490926a of hp/pyproject.toml.
- Every --compare matches bit for bit (ref, scaled, lu, jets): exit 0. The references were made on other machines or builds (dh370's ref_md690 on x86, T81 and I1169-dh170 on x86, I1238-mac/lu_md720 on a Mac); AGENTS.md says these checks give the same bits on every platform, except the ones that depend on the libm pow, which multidouble 6.9.0 and later no longer use. A staircase LU with P = 1 gives the same bits as before (multidouble 7.3.0).
- Every control fires: lu --mutate=norefine, jets --mutate=kappa, block --mutate=pivot and --mutate=link with --expect_fail exit 0 (the check itself fails). block (unmutated) passes.
- What would change these: a compare differing in one hash (then I stop and report); 7.3.0 changing the bits of the dense paths (the commit message says P = 1 is the same bits).

## Results

STOPPED by t5 at 2026-12-10 17:19 UTC (Nathan has dropped bit checks on the project's machines for crate bumps: multidouble's CI checks its arithmetic and hp's checks move to a CI workflow, AGENTS.md 9489757e2; the bump is in main as daa89a61a). The list ran in order; the 5th check was running, the rest never ran.

Build (commit 213ce8e13, low-memory recipe, CARGO_PROFILE_RELEASE_STRIP=false, nice 10, caffeinate -is): 561.5 s wall, largest process 7.72 GiB (8292220928 B), tree RSS peak 7.14 GiB sampled every 15 s (logs/build.log, logs/build_rss.log); the prediction was 10-30 min and 8-10 GB. The installed multidouble package reports version 7.2.0 and its direct_url.json names commit 40c4a553280afedf3249f054368c90ba1490926a, the one in hp/pyproject.toml.

| Check | Exit code | Result |
|---|---|---|
| ref --compare ref_md690.json --Ms=8..128 | 0 | 192 outputs bit-identical (814 s) |
| scaled --compare scaled_main.json | 0 | PASS, control fires (620 s) |
| lu --compare lu_md720.json | 0 | 31 outputs bit-identical (1652 s) |
| lu --mutate=norefine --Ms=32 | none | stopped at 17:19 UTC while running (it had printed the M 32 hashes up to jacobian_o) |
| jets, jets --mutate=kappa, block, block --mutate=pivot, block --mutate=link | not run | |

Predictions: every compare bit for bit (met for the three that ran), controls firing (the scaled control fired; the others did not run).
