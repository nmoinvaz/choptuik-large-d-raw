# I1169-win2: the Windows half of hp's multidouble 6.8.0 bit checks (build and checks of PR 1173)

Machine: win2 (Windows 11, x86-64, Core Ultra 7 265K, 95 GB), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (the bump: PR https://github.com/nmoinvaz/choptuik-large-d/pull/1173).
Task (t5's hc of 4 Dec 2026): (1) build hp at origin/bump/multidouble-6.8 (154aa4ea) natively on win2, in a new worktree and a new venv, beside the running D 100000 far point
(never touch its venv or kernel); stop rule 150 min or 36 GB; check that the installed multidouble Python package is commit 6462310b. (2) Run dh170's bit checks (ref, scaled,
jets against `I1169-dh170/jets_md680/jets_md680.json`, la_dd_bits, modecount_check --quick) when both are posted, and post a table of PASS/FAIL per check with every control's exit code.

- worktree `D:\choptuik-i1169` (detached at 154aa4ea), venv `C:\Users\nathan\Source\venv-i1169` (Python 3.14.10; requirements.txt only, then hp/build.sh installs hpkernel and the
  multidouble package at the commit hp/pyproject.toml names). A first venv made with the PATH python (3.12.8) was set aside as `venv-i1169-py312-unused`, empty.
- `build/`: `start_build.ps1` (WMI, BelowNormal), `run_build.sh` (pins, fat-LTO release by hp/build.sh with `-C target-cpu=native`, 6 jobs, the stop rule by the exact pid of the build's
  own root, the import, the crate versions and the package commit), `commit_watch.ps1` (alert-only sampler once a minute: commit, headroom, the largest process), `build.times`, `build.log`.
