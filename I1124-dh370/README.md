# I1124-dh370: the far-point residual's base time and thread timeline at D 100000 (#1124, parked)

Machine: dh370 (Fedora, i7-8700, 12 threads, 31 GB), `nice -n 10`, one run at a time. Corona's radstart and radtail jobs ran
beside the run (about 390% CPU together), so the load is high: load1 sampled each minute in `base/base8.load.log`.

Parked on 2026-11-29 (t5's order: #1121 step (c) first). The work to date is the base's 8-thread time and the tools. No change
to the residual has been made, so no bit hashes and no speed or memory comparison exist yet.

## Base: one residual at D 100000's gated state, 8 threads

State `I1098-win2/ladder/D100000/jump/jump_ks100600_ph.npz` (D 100000, M 32, 5 nodes, 4 Taylor blocks of 3674, 3105, 2909 and
3202 steps, 12886 steps, kc 260, kfreeze 3, ks 100600), 8 parts, `HP_HORIZON_RELAXED=1`. Kernel: hp tree f91c9c1e (branch
`wip/i1124-resid` at 3f4ad107: hp d40a9c62 over multidouble 1613695a, the tiled kernel of #1121 "A"), LTO off.

| quantity | value |
|---|---|
| residual wall time | 1602.83 s |
| process wall time (`time -v`, with setup) | 26:43.59 |
| user CPU | 7525.2 s |
| system CPU | 11.9 s |
| peak RSS | 8258 MiB |
| mean load1 over the run | 8.73 |
| bar for a change (0.7 of the wall time) | 1122 s |

Part hashes (sha256 of each part's bytes, first 16 hex digits), `base/base8.log`: 0a9939625ea2b18c 7da5396a93970298
6ac73dcdf70843dd 0f1a8b1d1803934c 9a0c2a55b4550336 18a178edab11fdc0 07b65ea1d0c1dd16 fe180a3ee4f220a9. `base/base8_ks100600.npz`
holds the parts (sha256 b36a64fb9a6dcd0e...), max |F| 2.8164e-05.

## Thread timeline (untraced run, `/proc` once a second)

`base/base8.tl.tsv` (per thread: time, tid, state, CPU ticks), summarized by `tools/tl_report.py` (`base/base8.tl.csv`). The
residual is 6 blocks (centre, 4 Taylor blocks, horizon), so at most 6 of 8 threads hold a block.

| threads running | share of the 1604 ticks |
|---|---|
| 1 | 40.3% |
| 2 to 4 | 2.0% |
| 5 | 9.2% |
| 6 and 7 | 2.3% |
| 8 | 46.3% |

Mean running threads 4.77, mean effective cores 4.70 (of 8). By 200 s bin the running threads fall from 6.3 (0 to 200 s) to
about 3 after 600 s, when the Taylor blocks are done and the horizon block runs alone between the bursts of its
end-of-order scopes (13 products on threads).

## Files

| file | what |
|---|---|
| `base/base8.{log,time,env,load.log}` | the run: result line, `time -v`, kernel and machine at start, load each minute |
| `base/base8.tl.tsv`, `.tl.csv` | per-thread `/proc` samples and the per-tick summary |
| `base/base8_ks100600.npz` | the 8 output parts |
| `tools/resid_run.py` | one residual: setup, timing, hashes, parts |
| `tools/run_resid.sh` | the unit's script: load log, memory guard, `/proc` sampler |
| `tools/tl_sampler.py`, `tools/tl_report.py` | the per-thread sampler and its summary |
| `tools/build.sh` | maturin build of a revision with LTO off, 16 codegen units, 4 jobs, nice 10 |
| `tools/bits_check.py` | the bit hashes of `residual_s` (od, qd) and the qd Jacobian's horizon rows at 6 columns, with a one-ulp control (written, not run) |
| `tools/trace_report.py` | summary of an `HP_TRACE` file (hp `672d550d`, `hp/src/trace.rs`; not built or run yet) |

An earlier start of this run (a unit set to nice 10 under a script that adds 10) was stopped after 1.5 minutes and discarded.
