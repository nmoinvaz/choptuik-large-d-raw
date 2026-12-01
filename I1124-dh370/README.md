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
| `speed/x_*` | the paired runs of base and A in the far points' environment: result line, `time -v`, kernel and environment, load each minute, per-thread `/proc` samples, the 8 output parts |
| `tools/trace_report.py` | summary of an `HP_TRACE` file (hp `672d550d`, `hp/src/trace.rs`), run on `trace/trace8.jsonl` |

An earlier start of this run (a unit set to nice 10 under a script that adds 10) was stopped after 1.5 minutes and discarded.

## The residual's timeline: `trace/trace8.*` (hp `672d550d`, `HP_TRACE`)

One residual at D 100000's gated state (ks 100600), 8 threads, 8 parts, dh370, nice 10, load 6.9 to 10.4 (corona's jobs):
1867 s wall (31:07), 7318 s user, 8307 MiB peak RSS. The base's run (1602.8 s, 8258 MiB) was at another load; this run
is not a speed result. Its 8 parts hash the same as the base's (`0a9939625ea2b18c .. fe180a3ee4f220a9`): the trace
changes no bit.

`trace_report.py trace/trace8.jsonl --threads=8 --bin=120` gives `trace8_report.txt` and `trace8_bins.csv`.

| stage | thread | from s | to s |
|---|---|---|---|
| prepare | 0 | 0.01 | 1.2 |
| left (centre block) | 0 | 1.2 | 5.6 |
| Taylor blocks (12886 steps) | 1, 3, 4, 7 | 1.2 | 361 |
| right (the horizon's Moebius series, `horizon_mob`) | 6 | 1.2 | 1865.7 |

The horizon block is the critical path: it runs from 1.2 s to the end, and the Taylor blocks finish at 361 s. It is a
loop of 100601 orders on one thread, with a rayon scope of 13 product steps at each order that forms squares.

| part of the horizon's 1864 s | seconds | share |
|---|---|---|
| end-of-order scopes (13 `Relaxed::step` tasks, 6286 scopes) | 944 | 51% |
| Cauchy sums (`Prod::sum`, 18 per order, 1.81M calls, mean 317 us), serial | 574 | 31% |
| `ssolve` (xx_k, 1.2 ms per order) | 121 | 6.5% |
| `psolve` (P_k, 1.2 ms per order) | 118 | 6.3% |
| other (series updates, `dtau`, `mul_recip`) | 107 | 5.7% |

The scopes by trailing zeros of k - 1 (the square's size), seconds in the scope:

| tz(k-1) | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| scopes | 3143 | 1572 | 786 | 393 | 196 | 98 | 49 | 25 | 12 | 6 | 3 | 2 | 1 |
| s | 21.7 | 29.7 | 34.1 | 37.3 | 40.2 | 43.8 | 48.9 | 58.6 | 68.9 | 113.6 | 148.7 | 52.5 | 246.1 |

Order 65537 alone is a 246 s scope (13 tasks of 1632 s together, longest 155.6 s); orders 49153 and 81921 take 79.7 and
53.9 s. The 13 tasks of all scopes total 6098 thread-seconds, 6.5 threads' worth over the 944 s: the scopes are
compute-bound (the tiled kernel's quadratic cost at 2^15 and 2^16 terms), not mostly idle. Perfect balance of the 13
tasks over 8 threads would take 830 s instead of 944 s.

Mean busy threads 4.44 of 8 (45% of thread-time idle): 1.8 after 1200 s, when the horizon thread runs its serial sums
and solves between the scopes.

### trace4: the same residual at 4 threads (`trace/trace4.*`)

2163 s wall (36:04), 5997 s user, 7885 MiB (peak RSS 8074016 kB by `time`), load 9 to 10. The 8 parts hash the same as the
base's and trace8's. The trace4 residual's horizon block starts at 236 s, not at 1 s: multishoot 4.1.0's
`try_block_states` runs the 6 blocks as `(0..nb).into_par_iter()`, the horizon is the last, and at 4 threads a worker takes
it only once its own Taylor block is done (thread 1, 2908 steps, ended at 236 s). The horizon then takes 1926 s (1864 s at
8 threads); its scopes 1056 s (944 s at 8), its sums 547 s, `ssolve` 114 s, `psolve` 110 s. At 8 threads the horizon starts at
1.2 s, so this scheduling costs nothing there.

## Change A: bits at D 1291 and D 6666 (`bits/`, hp `d2ead5df`)

`wip/i1124-a` forms the horizon's sums of one order in parallel (rayon scopes in `horizon_mob`; each sum is a function of
final series values, so the thread that forms it does not change the bits). Built in 9 min (`i1124-build-a`). `bits/*_small.*`
run base (`3f4ad107`) and `a` through `tools/run_bits.sh` at 8 threads on the states `D1291_jump_s.npz` (ks 2354) and
`D6666_jump_ks7300.npz` (ks 7300): `residual_s` od and qd, and the qd Jacobian's horizon rows at 6 columns, each clean and
with the one-ulp control. `bits/cmp_small.txt` (`bits_check.py cmp`): all six clean hashes identical, all twelve controls differ
(each run against itself and the other's), result PASS.

| state | residual | base | a |
|---|---|---|---|
| D 1291 | od | 15.94 s | 14.26 s |
| D 1291 | qd | 3.75 s | 3.40 s |
| D 1291 | jac | 35.83 s | 36.67 s |
| D 6666 | od | 91.25 s | 75.85 s |
| D 6666 | qd | 17.83 s | 17.42 s |
| D 6666 | jac | 223.15 s | 222.07 s |

Load (1 min) 6.9 to 14.4 for base and 11.1 to 14.0 for `a`, beside Corona's jobs, so the times are indicative only; the speed claim rests on `speed/`.

## Paired speed runs in the far points' environment (`speed/`)

Six runs, base and A alternating (base1, a1, base2, a2, base3, a3), one residual at D 100000's gated state (ks 100600), 8 threads,
`nice -n 10`, started 2026-11-30 06:36 UTC, one `systemd-run --user` unit at a time (`i1124-speed*`). Environment of the far points: `HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
OPENBLAS_NUM_THREADS=1`. Base is hp `3f4ad107`, A is `d2ead5df` (four rayon scopes per order forming the sums in parallel).
Three radcaseb processes (about 170% CPU each) and a python process (about 100%) ran beside every run, at the load log's first and last samples. Files: `x_{base,a}{1,2,3}.{log,env,time,load.log,tl.tsv}` and the
8 output parts `x_*_ks100600.npz`.

| pair | run | residual | user CPU | sys CPU | peak RSS | load (1 min): median, range |
|---|---|---|---|---|---|---|
| 1 | base1 | 1913.0 s | 7369.4 s | 12.4 s | 8257 MiB | 11.6, 7.3 to 18.0 |
| 1 | a1 | 1520.5 s | 7563.3 s | 109.1 s | 8293 MiB | 12.3, 9.8 to 14.0 |
| 2 | base2 | 1756.7 s | 7287.8 s | 10.3 s | 8271 MiB | 10.8, 7.3 to 13.4 |
| 2 | a2 | 1480.5 s | 7694.2 s | 101.5 s | 8257 MiB | 11.3, 7.9 to 13.1 |
| 3 | base3 | 1744.5 s | 7303.2 s | 10.2 s | 8243 MiB | 10.2, 7.2 to 13.3 |
| 3 | a3 | 1498.4 s | 7569.0 s | 104.8 s | 8245 MiB | 12.2, 8.7 to 13.7 |

| pair | wall a / base | user CPU a / base |
|---|---|---|
| 1 | 0.795 | 1.026 |
| 2 | 0.843 | 1.056 |
| 3 | 0.859 | 1.036 |

Median ratio 0.843 against the bar 0.70: **missed**. Peak RSS of A at most 8293 MiB, 1.004 times the base's largest (8271 MiB); the bar
is 9084 MiB (1.1 times 8258): met. A's sys CPU is about ten times the base's (about 105 s against 10 s), probably from the four scopes per order waking the
pool's threads (not measured); its user CPU is 2.6 to 5.6% higher.

Bits: the six residuals' 577 entries of 8 parts are identical byte for byte (0 entries differ from base1), and their hashes equal
base8's and the old-environment runs' (`0a9939625ea2b18c 7da5396a93970298 6ac73dcdf70843dd 0f1a8b1d1803934c 9a0c2a55b4550336
18a178edab11fdc0 07b65ea1d0c1dd16 fe180a3ee4f220a9`). The control (one ulp up in one entry of part 0, then of part 7, of a3's output)
changes one entry and the hash each time. `OPENBLAS_NUM_THREADS=1` did not change the bits: base and A hash the same with it
(here) and without it (`speed_oldenv/`). The base's time with it, 1745 to 1913 s, is not separable from the load by these runs: the
two runs without it took 1694.6 s (load 6.2 to 13.8) and 2326.0 s (load 11.6 to 18.0).

The base is stable within 0.7% between pair 2 and pair 3 (1756.7 and 1744.5 s, loads 10.8 and 10.2); pair 1's base ran under higher
load (to 18.0) and 9% slower. Gated-state qd and Jacobian bits of A are not run.

## Speed runs without `OPENBLAS_NUM_THREADS=1` (`speed_oldenv/`, superseded)

Three of the first alternating chain's runs, 8 threads, D 100000's gated state (ks 100600), nice 10, `HP_HORIZON_RELAXED=1` only.
The coordinator found that the far points also export `HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 OPENBLAS_NUM_THREADS=1`
(`far_point2.sh`, `far_point3.sh`); at `3f4ad107` `form_s.exact_recip()` and `exact_dmat()` default to on, so the one missing
setting is `OPENBLAS_NUM_THREADS=1`. The chain was stopped after `spd_base2` and restarted with all four (`speed/x_*`);
`spd_a2` was killed at its start (`speed_oldenv/killed/`). All three hash like base8 (`0a9939625ea2b18c ...`).

| run | build | residual | user CPU | sys CPU | peak RSS | load (1 min) |
|---|---|---|---|---|---|---|
| `spd_base1` | base `3f4ad107` | 1694.6 s | 7520.7 s | 10.5 s | 8243 MiB | 6.2 to 13.8 |
| `spd_a1` | A `d2ead5df` | 1632.1 s | 7573.6 s | 109.1 s | 8310 MiB | 7.7 to 17.4 |
| `spd_base2` | base `3f4ad107` | 2326.0 s | 7787.2 s | 14.7 s | 8278 MiB | 11.6 to 18.0 |

The same base took 1602.8 s (`base/`), 1694.6 s and 2326.0 s: the wall time follows the load of Corona's jobs on the 12
hardware threads (this unit runs at nice 10), while user CPU stays within 3.5%. A single wall-time ratio on this machine is
not a measurement; `a`'s sys CPU rises by 100 s (four rayon scopes per order wake sleeping workers).

## Change B: a spin-then-park team and per-lane residual closures (`ab6666/`, `ab100k/`, `bits/team*`)

`wip/i1124-team` (hp `31b4d003`, multidouble `wip/i1124-lane` at `280e695d`) runs the horizon's five sum phases and the per-lane
closures of `ssolve`/`psolve` on a team of `HP_TEAM` threads that spin up to 300 us (`HP_TEAM_SPIN_US`) after a job and then park,
instead of rayon scopes (`hp/src/team.rs`; `Relaxed::sum_lane`, `DMat::apply_lane`). Each job is one lane vector, so the bits equal
the serial ones. `HP_TEAM=1` turns it on, `HP_TEAM=0` (the default) leaves the base's paths; `HP_TRACE=<file>` adds the
accumulators (`hz_sum`, `hz_ssolve`, `hz_psolve`, `hz_step_scope`, `hz_step_serial`, `hz_apply`, `hz_dtau`). Built at 4 jobs
(`build_team/`). Environment: `HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1`, nice 10, 8 threads.
Radcaseb jobs ran beside every run; the load log is `*.load.log`.

Bits (`bits/{base,team0,team}_small.*`, `bits/cmp_team*_small.txt`, `bits_check.py cmp`): `residual_s` (od and qd) and the qd
Jacobian's horizon rows at 6 columns, with the one-ulp control, at D 1291 (ks 2354) and D 6666 (ks 7300): the clean hashes of
`HP_TEAM=1` and `HP_TEAM=0` equal the base's, all controls differ. The D 6666 octo residual's 8 parts hash the same in all six
runs below, and the D 100000 gated state's 8 parts hash `0a9939625ea2b18c 7da5396a93970298 6ac73dcdf70843dd 0f1a8b1d1803934c
9a0c2a55b4550336 18a178edab11fdc0 07b65ea1d0c1dd16 fe180a3ee4f220a9` in all six runs of the chain.

### D 6666, ks 7300 (`ab6666/a_*`)

| run | residual | user CPU | sys CPU | peak RSS | load (1 min): mean, range |
|---|---|---|---|---|---|
| base1 | 85.13 s | 333.1 s | 0.71 s | 736 MiB | 5.7, 4.6 to 6.7 |
| base2 | 83.57 s | 324.4 s | 0.66 s | 726 MiB | 8.8, 8.2 to 9.4 |
| `HP_TEAM=0` | 69.15 s | 351.5 s | 6.03 s | 740 MiB | 9.2, 8.9 to 9.6 |
| `HP_TEAM=1` | 52.21 s | 386.9 s | 1.22 s | 750 MiB | 7.0 |
| `HP_TEAM=1`, traced | 52.11 s | 388.3 s | 1.21 s | 748 MiB | 8.1 |

### D 100000, ks 100600, 8 parts, 8 threads (`ab100k/p_*`)

Alternating base (hp `3f4ad107`), team (`31b4d003`, `HP_TEAM=1`), 2026-11-30 12:01 UTC on, one unit at a time (`i1124-ab-100k`).

| pair | run | residual | user CPU | sys CPU | peak RSS | load (1 min): mean, max |
|---|---|---|---|---|---|---|
| 1 | base1 | 1588.4 s | 7441.0 s | 8.3 s | 8255 MiB | 8.5, 11.6 |
| 1 | team1 | 1132.6 s | 8472.2 s | 16.9 s | 8245 MiB | 11.5, 12.7 |
| 2 | base2 | 1599.3 s | 7486.6 s | 8.6 s | 8257 MiB | 8.9, 11.6 |
| 2 | team2 | 1131.6 s | 8467.0 s | 18.4 s | 8312 MiB | 11.6, 12.9 |
| 3 | base3 | 1596.3 s | 7468.0 s | 7.8 s | 8265 MiB | 9.0, 11.7 |
| 3 | team3 | 1133.7 s | 8488.2 s | 16.9 s | 8239 MiB | 11.7, 13.2 |

| pair | wall team / base | user CPU team / base |
|---|---|---|
| 1 | 0.713 | 1.139 |
| 2 | 0.708 | 1.131 |
| 3 | 0.710 | 1.137 |

Median wall ratio 0.710 against the bar 0.70: **missed** by 0.010 (the bar's time is 1117 s for the base's 1596 s). Peak RSS at most 8312 MiB
against the bar 9084 MiB: met. Bits: met. The team's runs saw a higher load (11.5 to 11.7 against 8.5 to 9.0 mean): the 4 threads of
radcaseb's two jobs beside it. sys CPU 8 s to 17 s (the 10x sys CPU of A is gone).

## Change B on multidouble 5.4.0 from crates.io: bits at D 1291 and D 6666 (`build_md54/`, `bits/md54_*`, hp `3698f400`)

`3698f400` replaces the git patch to `wip/i1124-lane` (`280e695d`) by `multidouble = "=5.4.0"` (`sum_lane`, `apply_lane`, `apply_dd_lane` released; the
siblings `modecount_cx` and `fastmul_bench` follow). Built as `build_team` was (`i1124-build-md54`, 4 jobs, LTO off, 16 codegen units, `target-cpu=native`):
14 min 37 s wall, peak RSS 3509 MiB, `multidouble v5.4.0`, `multisolver v0.2.2`, `multishoot v4.1.0` compiled from the registry, wheel sha256 `ebda5e06fc785ebe ..`.

`tools/chain_bits_md54.sh` (unit `i1124-bits-md54`) runs `run_bits.sh` on the same two states as above, `HP_TEAM=1` then `HP_TEAM=0`, `residual_s` od and qd and the
qd Jacobian's horizon rows at 6 columns, each clean and with the one-ulp control. It runs at **4 threads**, not 8: t53's job (4 threads) and two corona jobs left 4 of
the 12. `bits_check.py cmp` compares hashes only, and the base's are from 8 threads (trace4 had hashed like trace8 before).

| compare | clean hashes | controls | result |
|---|---|---|---|
| `md54_team_small` against `base_small` (`cmp_md54_team_small.txt`) | 6 of 6 identical | 12 of 12 differ | PASS |
| `md54_team0_small` against `base_small` (`cmp_md54_team0_small.txt`) | 6 of 6 identical | 12 of 12 differ | PASS |
| `md54_team_small` against `md54_team0_small` (`cmp_md54_team_vs_team0_small.txt`) | 6 of 6 identical | 12 of 12 differ | PASS |

| run | wall | user CPU | sys CPU | peak RSS | load (1 min), mean of samples |
|---|---|---|---|---|---|
| `HP_TEAM=1` | 17:04 | 4273 s | 9.9 s | 2236 MiB | 12.5 (35) |
| `HP_TEAM=0` | 17:41 | 3884 s | 20.2 s | 2235 MiB | 11.9 (36) |

These times are not a speed comparison: 4 threads on a machine at load 12 (t53's and corona's jobs beside them).

## Change B rebased onto t53's `wip/i1119-cuts`: bits at D 1291 and D 6666 (`build_reh/`, `bits/reh_*`, hp `437439bf`)

A rehearsal of #1132's rebase onto `wip/i1119-cuts` (`0592044d`, on the base's tip `d40a9c62`), run before t53's PR merges. Five commits on `0592044d`: the repin to
`=5.4.0` (`2ee98a2f`), change A (`79f816c8`), `trace.rs` (`3ec29df9`), the team (`8d118654`) and the `modecount_cx` fix (`437439bf`). The tree
**`d627b6bf9d5e6df7aa5e7be5f01857f7cbcc3916`** (commit `437439bf86f559332589d4274658d6e8d1019b56`) was sent to dh370 as a git bundle (sha256 `6aca44e8a717787a ..`)
and the commit and tree hashes were checked there. These rows stand for the merged tree only if its tree hash is the same; otherwise they are rerun.

Built as `build_md54` was (`i1124-build-reh`, 4 jobs, LTO off, 16 codegen units, `target-cpu=native`, ISA `avx2`): 26 min 55 s wall at load 10 to 12 (the md54 build
took 14 min 37 s at lower load), peak RSS 3947 MiB, `multidouble 5.4.0`, `multishoot 4.1.0`, `multisolver 0.2.2` from the registry, wheel sha256 `8490d067f7cfd633 ..`.

`tools/chain_bits_reh.sh` (unit `i1124-chain-reh`) is `chain_bits_md54.sh` on `site_reh`: the same two states, `HP_TEAM=1` then `HP_TEAM=0`, `residual_s` od and qd and the
qd Jacobian's horizon rows at 6 columns, each clean and with the one-ulp control, at 4 threads (t53's job and two corona jobs were beside them).

| compare | clean hashes | controls | result |
|---|---|---|---|
| `reh_team_small` against `base_small` (`cmp_reh_team_small.txt`) | 6 of 6 identical | 12 of 12 differ | PASS |
| `reh_team0_small` against `base_small` (`cmp_reh_team0_small.txt`) | 6 of 6 identical | 12 of 12 differ | PASS |
| `reh_team_small` against `reh_team0_small` (`cmp_reh_team_vs_team0_small.txt`) | 6 of 6 identical | 12 of 12 differ | PASS |

| run | wall | user CPU | sys CPU | peak RSS | load (1 min), mean of samples |
|---|---|---|---|---|---|
| `HP_TEAM=1` | 15:26 | 3940 s | 6.8 s | 1564 MiB | 11.3 (31) |
| `HP_TEAM=0` | 17:15 | 3790 s | 20.4 s | 1481 MiB | 11.3 (35) |

The peak RSS is about 700 MiB below the md54 rows' (2236 MiB): t53's two-slot rings. Not a speed comparison: 4 threads at load 11.
