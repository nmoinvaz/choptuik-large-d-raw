# I1122-dh370: hp's release build over multidouble with its forced inlining relaxed (baseline, A, B, B+)

Machine: dh370 (Fedora, i7-8700, 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1122

Test of whether hp's release build gets faster and smaller when multidouble's `#[inline(always)]` is relaxed.

| name | multidouble | hp (branch wip/i1122-inline) | what |
|---|---|---|---|
| base | 0d9c688f (release/5.1) | 391215a3 | hp d40a9c62 with the `[patch.crates-io]` rev moved to 0d9c688f |
| A | 1613695a (test/inline-relax) | f91c9c1e | every `#[inline(always)]` in `src/` is `#[inline]` (1455 sites) |
| B+ | 3d0487fe (test/inline-relax-bplus on release/5.1 0d9c688f) | eaffd84f | `#[inline(always)]` kept in `simd`, `v8`, `v8_neon`, `dd`, `qd`, `od`, `dv`, `qv`, `ov`, `linalg`, `pack`, `pack/dec` (637 sites), the other 813 `#[inline]`; `hot` and `outline` run in a `#[target_feature]` function on AVX backends. hp 391215a3 with the multidouble rev moved to 3d0487fe |
| B | 4108ddd7 (test/inline-relax) | a8166a6a | `src/simd.rs`, `v8.rs`, `v8_neon.rs` and the two_sum, quick_two_sum, two_prod, three_sum, three_sum2, exact_two_sum, vecsum, dep, on transforms keep `always`; the other 1197 sites are `#[inline]` |

Recipe (as the dh610 fastmul7 build, I1098-dh610/fastmul7_build): `RUSTFLAGS="-C target-cpu=native"`, LTO off, 16 codegen
units, `CARGO_BUILD_JOBS=4`, `nice -n 10`, from an empty target dir, rustc 1.99.1, as a `systemd-run --user` unit.
`tools/build.sh <variant> <plain|instr>` runs one build; `tools/survey_inline.py` and `tools/mk_variant_b.py` made the site
survey and variant B.

Each `build_<variant>_<mode>/` folder holds `env.txt` (start, end, versions, load at the start), `time.txt` (`/usr/bin/time -v`),
`sample.log` (every 30 s: load, MemAvailable, the largest rustc's RSS), `exit.txt`, and the build's log.

## Builds

The corona negative-mass `radstart` jobs (about 2 cores each, nice 10) ran beside every build (`env.txt` lists the top processes).

| build | start (UTC) | wall | peak RSS (`time -v`, largest process) | sampled peak, largest rustc | exit |
|---|---|---:|---:|---:|---|
| A (hp f91c9c1e) | 2026-11-29 15:01:02 | 9 m 37.55 s | 3.79 GB | 3.03 GB | 0 |
| B (hp a8166a6a) | 2026-11-29 15:11:18 | 9 m 07.90 s | 3.82 GB | 3.26 GB | 0 |
| B+ (hp eaffd84f) | 2026-11-30 05:41:12 | 20 m 33.60 s | 3.88 GB | 3.70 GB | 0 |
| base, 4 jobs, instrumented (`-Z print-mono-items`) | 2026-11-29 14:54:52 | none | none | 24.78 GB | stopped by hand at 14:58:57, rustc RSS 24.9 GB and rising |
| base, 1 job | 2026-11-29 15:20:39 | none | none | 26.59 GB (27.1e9 bytes) | stopped by hand at 15:28:49 (8 m 10 s), 25 GiB limit; exit 143 by construction |
| base, opt-level 0 `--emit=llvm-ir`, 4 jobs | 2026-11-29 15:35:04 | none | none | 26.33 GB (25.1 GiB) | stopped by hand at 15:40:36 (5 m 32 s) |

Memory units: `time -v` and the samples are in KiB, converted here to decimal GB (1 GB = 10^9 bytes).

- The baseline does not build on this machine inside the 25 GiB limit. One job and opt-level 0 do not lower its memory:
  one rustc holds the whole codegen of `_hpkernel` and grew about 2 GB per minute (`build_base_plain/HAND_STOP.txt`,
  `ir_base/HAND_STOP.txt`). So no baseline wall time, peak or kernel exists here, and A and B have no same-machine
  baseline on dh370: the same-machine comparison of the builds is on mm5 (`I1122-mm5`).
- Wheels (cp314, manylinux_2_34): A `afc83e60…1ee4` (20.5 MB), B `c992b20b…0e4b` (20.6 MB).
  Their folders stay on dh370 (`~/Source/i1122/dist_A`, `dist_B`, `site_A`, `site_B`); t56 (#1121) reads `site_A`.
- IR sizes per `define` (`tools/ir.sh`, `tools/ir_sizes.py`) were not measured: they need the baseline's IR as the
  denominator, and the baseline's IR emit passes the limit. A's and B's alone would not be a ratio.

`mono/base_counts.md` (from the instrumented build before its stop, `tools/mono_counts.py`): 214,486 monomorphized items,
243,111 copies (one copy per codegen unit that holds the item); multidouble's own functions are 9,306 items and 12,514
copies. The most copied multidouble functions are the `field::cs_*_into` family (1,792, 1,433 and 840 copies for the
three largest), each instantiated per element type (Dtn, Jet, Fun, Fu, DV, Du).

## Bit checks of the stored references (x86, AVX2, `tools/checks_stored.sh A` and `B`)

Each cell is the exit code the check must give and the one it gave, with its time. Controls (exit 1) must fire. Every
line of both `summary.txt` files is OK. `env.txt` records the sha256 of the stored references: `T81/ref_main.json`
`036336e7…dbda6`, `T81/scaled_main.json` `6cc193b3…96a1`.

| check | expected | A | B |
|---|---|---|---|
| `highm_check.py ref --compare=T81/ref_main.json` | 0 | 0, 148 s | 0, 119 s |
| the same with one hash of the reference changed (planted) | 1 | 1 | 1 |
| `highm_check.py jets --compare=anm-mac/jets_inputs/jets_inputs.json` | 0 | 0, 223 s | 0, 182 s |
| the same with `--mutate=kappa` | 1 | 1 | 1 |
| `highm_check.py scaled --compare=T81/scaled_main.json` | 0 | 0, 866 s | 0, 798 s |
| `octo_hashes.py` at ST (D 229.05, M 32), 4 threads, N 6: 12 lines | 0 | 0, 543 s | 0, 623 s |
| the same at ST2 (D 253.34) | 0 | 0, 393 s | 0, 398 s |
| the same at ST with `--mutate_dz 1`, compared with the unmutated lines | differs | differs | differs |
| `jet_by_order_check.py` at ST, N 6 | 0 | 0, 826 s | 0, 818 s |

- The octo-double lines (`checks_stored_A/octo_ST.txt` and `_B`) have no stored reference. A's and B's are byte-identical
  to each other here (`cmp`, exit 0, for ST, ST2 and the mutated run), and the baseline's lines on the same ISA are the
  comparison still to come (the x86 plan: baseline built on dh610 with `-C target-cpu=skylake`).
- Each `checks_stored_<V>/` folder holds `summary.txt` (the table above with times), one log per check, `env.txt` and
  `site.txt` (the `hpkernel` path that ran).
- The stored-reference checks also ran on win2 (`I1122-win2`) and the same-machine ones on mm5 (`I1122-mm5`).

## Tools

`tools/`: `build.sh`, `checks_stored.sh`, `checks.sh`, `base_watch.sh` and `unit_watch.sh` (the hand stops), `ir.sh`,
`ir_sizes.py`, `mono_counts.py`, `report_builds.py` (the build table above), `bench_rt.py` (the runtime bench for s8000,
o32 and dd80, not run yet: it waits for the x86 baseline), `survey_inline.py`, `mk_variant_b.py`.

## B+ (final variant)

`build_BP_plain/` is the B+ build, same recipe and folder layout as A and B. It ran at 1-min load 11.6 to 17.6 beside i1124's
`resid_run.py` (about 600% CPU, 8 GB), the corona jobs and other sessions, while A and B ran at 2.6 to 7.6, so its wall (2.1 times
A's) and CPU time are not comparable with theirs. The sampled peak is the largest rustc's RSS. The wheel is `dist_BP`
(sha256 `c61129f0b715...`, cp314, manylinux_2_34), the kernel is `site_BP` (isa avx2).

`hash_BP/` holds the bit checks of the B+ kernel, run by `tools/hash_bp.sh` (`hash_s.py`, 4 threads, nice 10): `hash_D6666.json`
(quad- and octo-double residuals, quad- and double-double Jacobian horizon rows, 6 columns) and `hash_D1291.json` (quad- and
octo-double residuals, full quad-double Jacobian), with one log per state. `stored_base_hash_D*.json` are the baseline's files
from `I1122-mm5/out_base/` (mm5, NEON). `compare_D*_stored.txt` is `hash_s.py --compare` of the two: all identical. In
`compare_D*_planted.txt` the stored file has one digit changed, and the comparison reports the difference (the control that
must fire). The in-run controls (one ulp in the input, the mutate-57 control) fired.

`asm/` holds the assembly of multidouble on this machine (rustc 1.99.1, `-C target-cpu=native`, x86-64 with runtime dispatch and
x86-64-v3): `res/<variant>_<x64|v3>.json` (`base`, `A`, `FBP` = the B+ tree 3d0487fe, `C4` to `C23`, the bisection rule sets),
`rules/`, `stress_dh.txt` (the long-operation stress crate's build time per rule set), `builds_dh.txt`, `tools/`. The results
are summarized in #1122, and `../I1122-mac/` holds the Mac's.


## G: the gated rule on dh370 (added 2026-11-30, t58)

`build_G_plain/` is hp eaffd84f over multidouble be2f8358 (#222, `release/5.1` with the gated rule), the recipe above (rustc 1.99.1,
`-C target-cpu=native`, LTO off, 16 codegen units, 4 jobs, nice 10, `systemd-run --user`, `tools/build_j.sh G plain`,
`tools/dh_setup_G.sh`). Wall 13 m 19.10 s, peak RSS 3.76 GB (`time -v`, largest process), 1-minute load 6.0 to 11.9 (corona
`radcaseb` jobs, an i1119 job and this task's own `series::ntt` timing run beside it). The forced baseline did not build here (table above).

`hash_G/` holds `hash_D6666.json` and `hash_D1291.json` (`tools/hash_bp.sh G`; AVX2 kernel, one-ulp control fired in both) and
`compare_D*_stored.txt`, all identical to the stored NEON baseline (`hash_BP/stored_base_hash_D*.json`, from
`I1122-mm5/out_base/`); `compare_D*_planted.txt` have one digit of the stored file changed and report the one difference.

`nttt/` is the `series::ntt` timing of #1122's gate: `trees.txt` (T0 main 09af079, T1 bba0002, T3 the simd commit 356e5cb,
T5 the gated main 713da19; T0n and T5n are T0 and T5 built with `-C target-cpu=native`), `ntt4_times.txt` (two rounds, the
three tests of the SSE2 job, `--test-threads=3`, `/usr/bin/time` wall and user seconds with the 1-minute load), the per-run logs
and the build logs. `tools/ntt_time4.sh` made them (`ntt_time*.sh` are its earlier forms, whose results are in `ntt_times.txt`).


## AJ and GJ: the far points' kernel A against the gated rule, D 1291 (added 2026-11-30, t58)

t5's order: one form-S residual and one jvp at D 1291, kernel A (the far points' build) against the gated rule, both native on this
machine, three alternating runs. Both kernels carry form S's `jvp_s`, which only `wip/i1117-jvp-s` has: `tools/far_setup.sh` adds
worktrees `hp_AJ` (hp f91c9c1e, over multidouble 1613695a with every site relaxed) and `hp_GJ` (hp eaffd84f, over multidouble be2f8358,
the gated `release/5.1` of #222) and applies `git cherry-pick -n a6f2eec4` in each, with no commit. A and GJ differ in the multidouble
base as well as in the inlining.

`build_AJ_plain/` and `build_GJ_plain/` are the builds (`tools/far_chain.sh`, `tools/build_j.sh`; the recipe above: rustc 1.99.1,
`-C target-cpu=native`, LTO off, 16 codegen units, 4 jobs, nice 10, `systemd-run --user`; `time.txt`, `sample.log`, `exit.txt`,
`site.txt` = isa avx2 and the `jvp_s` check). `far_chain.log` and `far_setup.log` are their logs.

`far/` is the timing, `tools/far_time.sh 3 3 qdr,odr,qdv,odv` over `tools/bench_far.py`: rounds in the order A, G; G, A; A, G; one
process per kernel per round (4 threads, nice 10, `HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1`),
on `I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz`, `v` = `default_rng(1117).uniform(-1,1)`. Per process the first call of
each operation is the warm-up and two are timed. `far_<V>.jsonl` has one record per call (wall, process CPU, 1-minute load before and
after, a sha256 of the output parts, `hpkernel.__file__`, and the one-ulp control on `v`, which must change the `jvp_s` hash);
`far_<V>_r<N>.log` the per-process logs; `far.log` the round times; `far_load.log` the load at each start (its "busiest" column is
`ps` lifetime-average CPU, so it keeps listing a stopped process: do not read it as load); `report.txt` is `tools/report_far.py far`,
which exits 1 when a hash differs between the kernels or a control did not fire (`tools/report_far_selftest.py far` checks both on mutated copies). `far_pilot/` is the
pilot of one residual and one `jvp_s` on A.

Beside the timing ran two corona `radcaseb` processes (nice 10). t53's `i1119-c2-check8` (`tangents_check.py`, pid 465982) was stopped
with SIGSTOP at 20:43 UTC (state T seen at 20:44:04) and resumed after 21:27.

`far/lanecount.txt` and `far/lanecount_classes.txt` count the calls to `core::core_arch` in the two native binaries
(`tools/lanecount.sh`: `objdump -d -C` on the extension module).
