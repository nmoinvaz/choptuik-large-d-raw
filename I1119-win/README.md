# I1119-win: hp's memprof extension does not build on the laptop in 6 GB of headroom; rustc working set against build minutes (#1119)

Machine: surface-laptop-4 (i7-1185G7, 4 cores, 31.8 GB RAM, about 21.7 GB free when idle). Step 3 of #1119 needs hp's
`_hpkernel` built with `--features python,memprof`. Rules: BelowNormal, `CARGO_BUILD_JOBS=2`, own folder, an alert-only
sampler, and I stop the build by hand when free RAM falls under 6 GB.

Tree: choptuik `wip/i1119-mem` at aaf596f (hp patched to multidouble `release/5.1`'s tiling, 0d9c688), profile `dev-o1`,
`RUSTFLAGS=-C target-cpu=native`, 2026-11-29 UTC.

| run | start | end | rustc max working set | lowest free RAM | how it ended |
|---|---|---|---|---|---|
| build 1, `make_ctx!` with its 15 widths | 09:12:13 | about 09:22:30 | 16.8 GB | 4.6 GB | stopped by hand (`taskkill /T /F`) |
| build 2, `make_ctx!` cut to `[4]` (this clone only, never committed) | 09:23:49 | about 09:30:30 | 17.6 GB | 4.0 GB | stopped by hand |
| `cargo check`, same tree, no code generation | 09:32:07 | 09:32:32 | 0.1 GB | 21.3 GB | exit 0 in 25 s |

- The cut to one width did not lower the peak: the front end is cheap (the check), and one instantiation's LLVM work
  was still growing 2 to 3 GB per minute at 17 GB. The curves are in `scripts/rustc_ws.sh`'s output on `build/mem.log`.
- The alert lines in `build/mem.log` (`ALERT free RAM under 6 GB`) mark where each build crossed t5's line. The stops are
  not in `build/status.log` because I made them by hand.
- A cheaper build on this machine is not known: the multidouble python helper (`build/build_md.log`, 09:10:41 to
  09:12:13, exit 0) builds fine.

Files:

- `build/mem.log`: the sampler, every 30 s: UTC, free RAM, the largest rustc working set, my process count.
- `build/status.log`, `build/build_hp.log`, `build/build_hp2.log`, `build/build_md.log`, `build/check_hp.log`: logs.
- `scripts/`: what ran (`build.ps1`, `build2.ps1` with the `make_ctx!` cut, `chk.ps1`, `sampler.ps1`, the helpers), and
  `rustc_ws.sh`, which tabulates rustc's working set against minutes since a build start.

The memprof profile itself follows from a machine with room for the build (#1119).
