# I1122-mac: assembly of multidouble's forced-inlining variants on x86-64, x86-64-v3 and aarch64, with the bisection, stress runs and the #1122 comment tables

Machine: the coordinator's Mac (Apple M5, macOS, rustc 1.94.0, cargo 1.94.0). The x86-64 rows are cross-compiled
(`--emit asm`, target `x86_64-unknown-linux-gnu`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1122
Written by t58 (runner `choptuik-mac-i1122-me`), 2026-11-29.

Variants (multidouble): base = every `#[inline(always)]` kept (`release/5.1` 0d9c688, `main` 561efc1); A = every site
relaxed to `#[inline]`; B+ = `#[inline(always)]` kept in `simd`, `v8`, `v8_neon`, `dd`, `qd`, `od`, `dv`, `qv`, `ov`, `linalg`,
`pack`, `pack/dec`, and `hot`/`outline` run in a `#[target_feature]` function (3d0487fe on `test/inline-relax-bplus`; the pull
requests are nmoinvaz/multidouble#222 for 5.1 and #223 for main).

Contents:

- `res/<variant>_<target>.json` and `.txt`: `tools/asm_analyze.py` over the asm of the crate and its probe functions
  (`probe_src/lib.rs`): instructions, largest function, lane calls (calls to `core::core_arch`), arithmetic calls, per probe.
  Targets `x64` (runtime dispatch), `v3` (x86-64-v3), `arm` (aarch64). Variants `base`, `A`, `C4` to `C23` (rule sets, below),
  `F51` (final, 5.1, fbc8287), `B51` (its base, release/5.1 7f74988), `FMAIN` and `MBASE` (final and base on main). `base` is
  release/5.1 e645ce6, one commit before B51 (it lacks one `series.rs` change; the two differ by 9 instructions on x86-64); `A` is on e645ce6.
- `rules/C<n>.json` and `.count`: the files, names and closures each rule set keeps forced; `tools/make_variant.py` applies one
  to a worktree, and the `.count` is its kept and relaxed site count.
- `builds.txt`: start, end and exit code of every asm build. `stress.txt`: the stress crate's build times (`tools/stress_*.sh`).
- `table_mac2.md`: the earlier whole-crate and probe tables.
- `tools/mkcomment.py`, `mkcomment_tables.py`, `mkhp.py`, `bisect_table.py`, `mkpr.py`, `mkbody.py`: make the #1122 comment and the pull
  request bodies from `res/` and `rules/`. They read dh370's results from `res_dh/`, which is `../I1122-dh370/asm/res/`, and
  its stress times from `stress_dh.txt`, which is `../I1122-dh370/asm/stress_dh.txt`. `mkhp.py` reads the hp build and hash files of `../I1122-dh370/`. Run them in a folder that holds `res`,
  `res_dh`, `rules`, `stress.txt` and `stress_dh.txt`.
- `tools/final_asm.sh`: the final asm of a tree on all three targets.

The dh370 asm (rustc 1.99.1, native) is in `I1122-dh370/asm/`.

Main, after the merge of the series PRs (main at 0b964f3): `MBASE2` is main there and `FMAIN2` the rebased change (454e79f and
917075a; `src/series.rs` took main's text and the 26 attribute swaps were applied again). `res/*MBASE2*` and `*FMAIN2*` are their
assembly, `run_main2.sh` and `main2.log` the run, `pr_body_222.md` and `pr_body_223.md` the pull request bodies. `MBASE` and
`FMAIN` (main at 561efc1) are superseded.

## N24: the gated rule (2026-11-30)

`#[cfg_attr(any(target_arch = "aarch64", target_feature = "avx2"), inline)]` with the complementary `inline(always)` on the
relaxed sites, so generic x86-64 keeps the forced code. Variants in `res/`: `MBASE7` (main before the change), `SIMD1`
(main with the simd commit only), `N24M` (main, gated; multidouble `wip/i1122-n24-main`), `B51P` (release/5.1 before),
`S51P` (5.1 with the simd commit), `N24RP` (5.1, gated; `wip/i1122-n24-5.1`), `C24M` (the C24 rule on main). Compare two
with `tools/cmp_same.py A B x64 v3 v4 arm`; the PR bodies are `tools/body_main2.md` and `tools/body_51_2.md`, made by
`tools/mkbody2.py`. Logs: `tools/run_n24*.log`.
