# I1157-dh170/bits verdict: x86 Linux bit check of main's hp (multishoot 5.3.2)

dh170 (Fedora 45, Linux x86-64, i7-7700, `hpkernel.isa()` avx2, rustc 1.99.1). Worktree `~/Source/choptuik-1157` at origin/main
f3ef2182 (its `hp/` tree e5d20eb8 equals origin/main f9246759's, the head when the checks ended; the diff between them is one
`findings.csv` line). The build and all checks ran inside the capped unit `i1157run` (`MemoryMax=26G`, swap 0), 2026-12-04
02:47:04 to 03:14:34 UTC. Criteria: `README.md`, written before the build. Report = the #1157 comment and the message to t5.

## Verdict

Every row passes with the exit code its criterion names. The build was not killed: exit 0, 14 min 46 s, cgroup `memory.peak`
8.11 GB (maximum RSS of one process 7.40 GB), `oom 0 oom_kill 0`. All 72 `ref` outputs, 22 `scaled` lines and 28 jet outputs
are bit-identical to the stored references, each check's control fires, and `ref` against the Windows reference also passes.

| check (from `hp/`) | exit | result |
|---|---|---|
| build: `hp/build.sh`, low-memory recipe, cap 26 GiB | 0 | 14:46 wall, peak 8.11 GB (cgroup), 7.40 GB (one process), no OOM event |
| `highm_check.py ref --compare=T81/ref_main.json --Ms=48,64,80` | 0 | PASS: 72 outputs bit-identical (M 48 19 s, M 64 44 s, M 80 88 s) |
| control: `ref --Ms=48` against a copy of the reference with one hash character changed | 1 | FAIL: 1 of 24 outputs differ; the line names `M = 48 jacobian_f64` |
| extra: `ref --compare=T45-win/scratch/t45/diag/ref_new.json --Ms=48,64,80` | 0 | PASS: 72 outputs bit-identical |
| `highm_check.py scaled --compare=T81/scaled_main.json` | 0 | 22 of 22 bit-identical; control (scale wrong at order 7, M 192) fires; PASS |
| `highm_check.py jets --compare=anm-mac/jets_inputs/jets_inputs.json` | 0 | PASS: 28 outputs bit-identical |
| same with `--mutate=kappa` | 1 | FAIL: 28 of 28 outputs differ, as it must |

Crates (`hp/Cargo.lock` and the strings in the built `.so`): multidouble 6.4.0, multishoot 5.3.2, multisolver 0.3.1; Python
package multidouble at 372709037a. `hp/` kernel files differ from 740b026d by 0 diff lines. These match the Windows run of #1157
(win2, 8cf05770, exit codes 0, 0, 0, 1 and the same counts 72, 22, 28 of 28).

## Disclosures

| # | item | detail |
|---|---|---|
| D1 | jets M 32 input | the log prints "M = 32 input: this machine's a0c329b2dbe896e9, the reference's 710ec9904d60d5ac (DIFFERENT)": numpy's resampling of the M 48 state differs here too, as on Windows. The run uses the stored inputs, so the 12 M 32 outputs are bit-identical. M 48 and M 64 inputs are the same as the reference's |
| D2 | ref control's printed hashes | the line reads `7ea64a032271b0f5 DIFFERS from 7ea64a032271b0f5`: the changed character is the last of a longer hash (`tamper_note.txt`), beyond the 16 printed |
| D3 | build cost against AGENTS.md | AGENTS.md says the release build takes about 31 min and 24 GB on Linux and 150 min and 29 to 31 GB on Windows. Here 14:46 and 8.1 GB peak (7.4 GB RSS of one process); win2 in the same issue: 3040 s and 5.92 GB rustc working set. Mine is the low-memory recipe at 6 jobs, win2's the fat build at 6 jobs. Not edited (AGENTS.md is t5's); the figures look stale since multishoot 5.x |
| D4 | the head built | the worktree is f3ef2182, not f9246759 (main moved by one `findings.csv` line while the build ran); the `hp/` tree is identical (e5d20eb8) |
| D5 | machine | AVX2 only (i7-7700): the AVX-512 and NEON builds in AGENTS.md are other machines. One build, one run of each check |
| D6 | threads | the three check chains ran side by side at nice 10 with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`, `--threads` at its default 2; I did not test whether the outputs depend on it |

## What this does not show

- ARM (mm5) is not covered; that is its own row of #1157.
- The checks compare against stored references only at the resolutions whose plan is stored (M 48, 64, 80 for `ref`; the jets at
  M 32, 48, 64), as AGENTS.md states.
- `memory.peak` is the unit's whole cgroup (build plus the sampler), not rustc alone.

## Files

```
I1157-dh170/
├── README.md                    folder title and pointer
└── bits/
    ├── README.md VERDICT.md     setup and pass criteria (written first), this file
    ├── run1157.sh               the driver run inside the capped unit
    ├── exit_codes.txt versions.txt build.log mem.log checks.done
    ├── bits_ref.log bits_ref_control.log bits_ref_T45win.log bits_scaled.log bits_jets.log bits_jets_control.log
    ├── ref_main_tampered.json tamper_note.txt     the control's input
    └── refs/                    the references' blobs as used (T81, T45-win, anm-mac/jets_inputs)
```
