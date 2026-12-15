# I1294-mm5: build of main 55e8acb2 (multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1) into a new venv on mm5

Machine: mm5 (macmini-m5-pro, Apple M5 Pro, 18 cores, 48 GB, macOS 27.2.1, arm64).
Task: t5's 22:29 UTC order (m381), rollout of https://github.com/nmoinvaz/choptuik-large-d/pull/1294 (state MERGED at 22:31 UTC).

Worktree ~/Source/choptuik-i1294 (detached at 55e8acb2e8506dc50fb3cba836d447a431c90599), venv ~/Source/venv-1294.
D's FFT form (HP_FFT_DMAT) stays unset. The running h22 lanes keep ~/Source/venv-1274 and ~/Source/choptuik-1153q.

Bars, written before the build (2026-12-15 22:32:19 UTC): see forecast.md. Passes when build.sh exits 0, the banner line prints, hp/Cargo.lock
holds multidouble 10.3.0, multishoot 10.1.1 and multisolver 0.9.1, the multidouble package's commit (direct_url.json) equals
hp/pyproject.toml's, and the lanes' venv is bit for bit unchanged (check_1294.sh; its --mutate controls must fail).
