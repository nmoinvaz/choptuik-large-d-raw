# I1122-win2: hp's release build of variant A (multidouble with `inline(always)` relaxed to `inline`) on Windows

Machine: win2 (hostname NATHAN-PC, `hc` name desktop-pc), Windows, 95.5 GB, rustc 1.96.0 msvc, Python 3.14.10 venv, maturin 1.16.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1122 (step 4, and the stored-reference bit checks).

- hp `f91c9c1e` (wip/i1122-inline) over multidouble `1613695a` (test/inline-relax, variant A).
- Recipe: `RUSTFLAGS=-C target-cpu=native`, 4 jobs, LTO off, 16 codegen units, `maturin build --release`, Normal priority,
  started through WMI (`Win32_Process.Create`), own `CARGO_HOME` and target dir under `C:\Users\nathan\Source\i1122`.
  Beside it ran #1119's rustc at a 59.7 GB working set (not touched).
- Cap 6 h; not reached.

| | |
|---|---|
| start, end (UTC) | 2026-11-29 15:14:49, 15:22:41 |
| wall | 7 m 51.96 s |
| exit | 0 |
| peak working set, whole process tree (max of 10 s samples) | 3.02 GB |
| peak working set, largest single process (`PeakWorkingSet64`) | 3.11 GB |
| wheel | `hpkernel-0.1.0-cp314-cp314-win_amd64.whl`, sha256 `0127a10a450d1e9dbfe6536a903d7175aa455cfdfced6036afa062b1ecfd87ce` |
| import | `hpkernel` imports, isa avx2 (`build_A/site.txt`) |

`build_A/`: `env.txt` (start state), `sample.log` (10 s samples: tree working set, largest process working set, its peak, number of processes, free GB),
`time.txt`, `build.log` (cargo's stderr), `wheel.sha256`, `site.txt`, `exit.txt`. `tools/`: `winbuild.ps1`, `launch.ps1`.

The in-script import check failed because `Expand-Archive` does not take a `.whl`; the wheel was unpacked with `python -m zipfile -e` and imported afterwards (`smoke.ps1`, in `tools/`). The files were written by PowerShell as UTF-16 and converted to UTF-8 here.

## Bit checks of the stored references (A, avx2, `site_A`, hp f91c9c1e)

Run from `checks_stored_A/` against the read-only raw clone `D:\choptuik-large-d-raw-743p`, with the stored files'
sha256 in `env.txt`: all four equal the dh370 run's (`T81/ref_main.json` `036336e7…dbda6`, `T81/scaled_main.json`
`6cc193b3…96a1`, `jets_inputs.json` `7b12204d…8d58d`, `jets_inputs_inputs.npz` `a68ea574…81a6d`).
Each row is the exit code the check must give and the one it gave, with its time and the check's own verdict line.

| check | expected | got | time | verdict line |
|---|---|---|---:|---|
| `highm_check.py ref --compare=T81/ref_main.json` | 0 | 0 | 39 s | PASS: 72 outputs bit-identical |
| the same with one hash of the reference changed (planted) | 1 | 1 | 6 s | FAIL: 1 of 24 outputs differ |
| `highm_check.py jets --compare=jets_inputs.json` | 0 | 0 | 80 s | PASS: 28 outputs bit-identical |
| the same with `--mutate=kappa` | 1 | 1 | 86 s | FAIL: 28 of 28 outputs differ |
| `highm_check.py scaled --compare=T81/scaled_main.json` | 0 | 0 | 324 s | PASS (its control fires: Newton step differs) |
| `highm_check.py ref --compare=T45-win/scratch/t45/diag/ref_new.json` | 0 | 0 | 47 s | PASS: 72 outputs bit-identical |

The Windows build of A reproduces the stored references bit for bit. The `jets` check runs on the stored plans and
inputs, as AGENTS.md asks. `summary.txt` has the times; `.log` and `.err` are each
check's stdout and stderr. No octo-double or `jet_by_order` check ran on Windows.
