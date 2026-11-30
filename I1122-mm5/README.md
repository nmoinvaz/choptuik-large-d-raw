# I1122-mm5: hp's release build over multidouble with its forced inlining relaxed (A, B) against the baseline, builds, bits and runtime on the M5 Pro

Machine: macmini-m5-pro (`hc` name), Apple M5 Pro, macOS, rustc 1.100.0, `-C target-cpu=native`, strip off, default release
profile (fat LTO, one codegen unit), 4 jobs, nice 10. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1122
Written by t58 (runner `choptuik-mac-i1122-me`), 2026-11-29.

Variants (multidouble `test/inline-relax`, hp `wip/i1122-inline`):

- baseline: hp d40a9c62 over multidouble 09f1118b (`fastmul7-site`'s tree, built 2026-11-26; its build row is that
  record, its kernel is `site_base` there).
- A: every `inline(always)` is `inline`. multidouble 1613695a, hp f91c9c1e.
- B: selective, 251 `inline(always)` kept. multidouble 4108ddd7, hp a8166a6a.

Contents:

- `report.md`: every table of the issue's mm5 part, made by `tools/report_mm5.py` from the files below (builds, same-machine
  hash equality per call, runtime medians per call and the per-round pairs of each pass, the load table).
- `out_base/`, `out_A/`, `out_B/`: per kernel, the build record (`time.txt` from `/usr/bin/time -l`, `watch.log`,
  `sample.log`, `env.txt`, `build.log`, `exit.txt`, `site.txt`, `wheel.sha256`; the baseline has no build files), then the
  same-machine bit checks: `hash_D1291.json` (full quad-double Jacobian) and `hash_D6666.json` (six horizon-row columns) from
  `hash_s.py`, `octo_ST.txt` and `octo_ST2.txt` from `octo_hashes.py`, `octo_ST_mutate.txt` (base only, the control that must
  differ), `jet_by_order.log` (series by order). `compare_D6666.txt` is `hash_s.py --compare` of base against A at D 6666 (all
  identical); `compare_planted.txt` is the same comparison against `hash_D1291_planted.json`, a copy of A's hash with one
  digit changed, and it reports the one difference (the comparison's control, which must fire).
- `out_bench/` pass 1: runtime, kernels alternate per state and round (2 rounds; at D 1291 the quad- and octo-double residuals and the
  quad- and double-double Jacobian columns, at D 6666 the quad- and octo-double residuals).
- `out_bench2/` pass 2: D 6666 only, kernels alternate per call (3 rounds).
- `out_bench3/` pass 3: D 1291 only, kernels alternate per call (3 rounds).
- `chain.out`, `tools/`: the driver scripts and the log of the build chain.

Reading the runtime tables: every pass ran beside the D 20000 `form_s.py` campaign on this machine (1-min load 4.7 to 31,
that job at 188 to 1600% CPU, except at one process, the B build's D 6666 round 2 of pass 1, where `form_s.py` was
not running at the start and the load of 12 came from other jobs; `bench_load.log` has the load, the job's CPU and its
RSS at each process). These are loaded
runs. Their pooled medians and per-round ratios vary by 30% or more from round to round for the residual calls, so they
carry no verdict against the 5% bar; the clean table of #1122 is the one from `I1122-macbook-air-m3`. The A and B builds
here also ran under that load (their wall times are upper bounds).

The raw state files the scripts read are in the raw repository, with their sha256:

- D 1291: `I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz` (85b03792cf36...).
- D 6666: `I1098-dh610/ladder/D6666/tail_y/release_ls_h23_D6666.0000.npz` (ad8c0f209b22...). The scripts read the same bytes at
  `I1098-mm5/ladder/D20000/start/src/` on mm5's clone, a path the repository does not hold.
- Octo-double: `I903-win2/ks_chain/leg07_D222.0000_ks240/anm_pin3_D229.0509.npz` (11af88ee74fb...) and
  `I608-dh610/restart4_d6/anm_pin3_D253.3382.npz` (6104b50389e2...).


## G and F: the gated rule against the forced `release/5.1` (added 2026-11-30, t58)

Variants over hp d40a9c62 (`tools/setup_gf.sh`), each with `[patch.crates-io] multidouble` at one revision:

- G: multidouble be2f8358 (#222, `release/5.1` with the gated rule: `#[inline]` on aarch64 and AVX2, `inline(always)` kept
  on generic x86-64).
- F: multidouble ede39e93, the base of #222 (every site forced).

`out_G/`, `out_F/` have the same layout as `out_A/`: build record (`time.txt`, `sample.log`, `env.txt`, `watch.log`, `build.log`),
then `hash_D1291.json`, `hash_D6666.json`, `octo_ST.txt`, `octo_ST2.txt`, `jet_by_order.log` and the `compare_*` files
(`hash_s.py --compare`: D 1291 and D 6666 against `out_base/`; G also against F and A, and `compare_planted.txt`, the control
that must report one difference). The octo-double hash files of G and F are byte-identical to `out_base/`'s. `chain_hg.out` and
`tools/chain_hg.sh` are the driver; it ran with a D 50000 `form_s.py` job on the machine.

| build (fat LTO, one codegen unit, 4 jobs, nice 10) | wall | peak RSS (`time -l`, largest process) |
|---|---:|---:|
| F | 1674.47 s | 27.62 GB |
| G | 833.60 s | 12.28 GB |

1-minute load during the build: F 4.7 to 8.8, G 5.5 to 9.7.
