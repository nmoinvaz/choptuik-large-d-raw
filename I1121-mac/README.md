# I1121-mac: the 32-bit NTT in multidouble's relaxed series products, tests, hashes and benches on the Mac (#1121)

Apple M5 (10 cores, 32 GiB, macOS 27.0.1, NEON), `nice -n 10`, two processes at most, cargo through a lock. rustc 1.94.0.
Code: nmoinvaz/multidouble, branch `wip/i1121-ntt-series` (release/5.1 at 0d9c688f plus 8 commits, tip 818a29e, PR #212)
and `wip/i1121-ntt-series-main` (the same 8 commits on main, tip 367d4cd, PR #213).

## Files

| file | what |
|---|---|
| `mac-final2-neon.log`, `mac-final2-portable.log` | `cargo test --release` on 818a29e, default (NEON) and `--features portable`; last line `exit 0` |
| `main-neon.log`, `main-portable.log`, `main-*.env`, `main.done` | the same on 367d4cd (main); the exit codes are in `main.done` |
| `mac-clippy-*.log`, `main-clippy-*.log`, `main-fmt.log` | `cargo clippy --all-targets --features mutate -- -D warnings` (and with `portable,mutate`), `cargo fmt --check`; `exit 0` |
| `mac-wide2*.log`, `mac-probe.log` | the wide-spread tests (planner limits up to 16 times the spread) and the probe that set the per-expansion range |
| `mac-bench2.log`, `.env`, `bench-ntt-vs-f64.md` | `cargo bench --bench series` on 818a29e: NTT against the f64 tiles (`MUT_NO_NTT`), one thread; the table has signed changes |
| `cal-mac.{1,2,3}.txt`, `tools/fit.py` | `calibrate_ntt` rows and the least-squares fit of the cost constants (within 15% of all 15 rows) |
| `hash/` | the `mullow` output and `Stats` hash program (`main.rs`) built against 0d9c688f (`a/`) and the branch (`b/`), with the outputs |
| `earlier-tree/` | logs of the tree before the 8x/16x limits (17bd785), kept for the record |
| `tools/` | the chain scripts and `tab.py`, `tab2.py` that format the bench |

## Hashes against 0d9c688f (check 2, multidouble level)

`hash/main.rs` hashes every output limb and the `Stats` of `mullow` over 17 shapes of up to 8192 terms (flat, decaying,
gapped; three block settings; `DV`, `QV`, `OV`).

| set | route | against 0d9c688f |
|---|---|---|
| short (`a.out`, `b2.out`) | default | identical (52 lines) |
| long, `MD_HASH_MUT=128` (`MUT_NO_NTT`) | f64 tiles | identical |
| long, `MD_HASH_MUT=0` | NTT | differs (expected: the pair is formed by the NTT) |
| short, `b2.ctl.out` | a changed route | differs (the control fires) |

## Bench (M5, one thread, criterion, 10 samples)

Octo-double, one pair of two flat series, outputs 2^15 - 1, 2^16 - 1, 2^17 - 1: 412 to 175 ms, 1747 to 351 ms, 7219 to
846 ms. Series whose exponents drift like D 50000's blocks: -37%, -59%, -43% (octo-double, sides 8192, 16384, 32768).
The one loss: quad-double decaying series at sides 16384 and 32768 (n 14000), +10.7% and +10.5%, where the cost model
(one constant set from this machine) prices the NTT below the tiles. All rows are in `bench-ntt-vs-f64.md`.
