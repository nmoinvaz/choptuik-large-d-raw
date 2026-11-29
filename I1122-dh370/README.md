# I1122-dh370: hp's release build over multidouble with its forced inlining relaxed (baseline, A, B)

Machine: dh370 (Fedora, i7-8700, 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1122

Test of whether hp's release build gets faster and smaller when multidouble's `#[inline(always)]` is relaxed.

| name | multidouble | hp (branch wip/i1122-inline) | what |
|---|---|---|---|
| base | 0d9c688f (release/5.1) | 391215a3 | hp d40a9c62 with the `[patch.crates-io]` rev moved to 0d9c688f |
| A | 1613695a (test/inline-relax) | f91c9c1e | every `#[inline(always)]` in `src/` is `#[inline]` (1455 sites) |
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
