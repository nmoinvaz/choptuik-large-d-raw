# I1157-mm5/bits: native release build of main's hp on the Mac mini M5 Pro and the bit checks against the stored references

Machine mm5 (Mac mini M5 Pro, 18 cores, 48 GB, macOS 27.2.1, NEON). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1157 (t5's comment 7396408899 on #1098, part 2). Runner claude-me.

Code: main at 8fd4c93b, worktree `~/Source/choptuik-i1157`. Its `hp/` is the same as 740b026d's (`git diff 740b026d
8fd4c93b -- hp` is empty): multishoot 5.3.2, multisolver 0.3.1, multidouble 6.4.0 (Rust), multidouble's Python package
at commit 372709037a16. Build: `hp/build.sh` (release profile, fat LTO, `-C target-cpu=native`) in a new venv
`~/venv-i1157` (Python 3.14.10, requirements.txt pins), at nice 10 with `CARGO_BUILD_JOBS=4`. References: raw
`T81/ref_main.json` (7fa3eba9), `T81/scaled_main.json` (ba9d3f40), `anm-mac/jets_inputs/jets_inputs.json` (0807f73d),
blob-checked by `bits_1157_mm5.sh` before the build.

Memory rule (changed 2026-12-04 02:22 UTC): the build peaks at about 24 GB. The D 50000 k* re-converge (#1098) peaks at
28.8 GB in its Newton-Krylov target solve (mem.log of its folder; 7.4 GB was the Jacobian phase's peak, the first
number I posted), so the two do not fit in 48 GB and the build never runs beside it. `bits_1157_mm5.sh` waits for the
re-converge's `job rc` line and then for free + inactive + speculative memory of 33 GB or more on three samples a
minute apart. A watchdog kills only this build, and only if less than 1.5 GB is left. The first version of the gate
(memory only) was stopped before it opened.

## Bar (written 2026-12-04 00:27 UTC, before the build)

| stage | predicted | fails if |
|---|---|---|
| build | exit 0; 25-45 min; peak 21-26 GB; `hpkernel.isa()` and `multidouble.isa()` both `neon` | exit not 0, another isa, or the watchdog fires |
| `ref --Ms=48,64,80` | exit 0, `PASS: 72 outputs bit-identical` | exit not 0, or not 72 |
| `scaled` | exit 0, control fires, `PASS` | exit not 0, or the control does not fire |
| `jets` | exit 0, `PASS: 28 outputs bit-identical` | exit not 0, or not 28 |
| `jets --mutate=kappa` (control) | exit 1, `FAIL: 28 of 28 outputs differ` | exit 0, or fewer than 28 differ |

The precedent is macm3's run on main 785a06e0 (raw `I1145-macm3`, `release-dev` profile): the same four results.
A result outside the bar stops the work and is reported.
