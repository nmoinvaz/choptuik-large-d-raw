# I1119-dh370 step 4: cut 2's n tangents give step 3's bits on x86 at 1, 4 and 10 threads

Raw data for #1119 step 4 (cut 2, `Dun<N>`/`Qun<N>` tangents per evaluation, hp commit `14b67244`) on dh370-fedora (i7-8700,
6 cores / 12 threads, 31 GB, Fedora, AVX2), 2026-11-30. The machine is shared with t56 and t58, whose jobs ran beside these,
so the seconds in the rows are noise; nothing here is a timing. One run at a time, nice 10. The memory rows of cut 1 and cut 2 are
on the macbook-air-m3 (`../../I1119-macbook-air-m3/`), the cut 1 bit rows on the Mac (`../../I1119-mac/step4/`).

## Build

`maturin build --profile dev-o1 --features python,memprof`, `RUSTFLAGS=-C target-cpu=native`, 2 jobs, nice 10, rustc 1.99.1.
hp is `wip/i1119-mem` at the cut 2 commits (`3e6c2780`, `a78c65cb`, `14b67244`); multidouble is a `[patch]` to a path, the local
merge `1c75555` (B+ over 5.2.0, `70ef52d`: the forced inlines of `dual.rs` relaxed, so the from-scratch compile fits), not a
release. Each build dir in `logs/` holds `env.txt`, `time.txt`, `build.log`, `sample.log` (rustc RSS and free memory every
30 s) and, for the finished ones, `exit.txt`, `site.txt` and `wheel.sha256`.

| dir in `logs/` | hp `form_s.rs` sha256 | multidouble | result | wall | rustc RSS, summed, peak | lowest free |
|---|---|---|---|---|---|---|
| `build_c2_try1_throttled` | `da27b39c` | `md_B51` (357 `inline(always)` in `dual.rs`) | stopped by hand, last sample 09:40 | 6.8 min | 22.1 GiB | 4.6 GiB |
| `build_c2_try3_forced` | `da27b39c` | `md_B51` | stopped by hand, last sample 09:56 | 14.8 min | 26.0 GiB | 2.9 GiB |
| `build_c2_try_wrong` | `da27b39c` | `md_B51` | one sample; `build_c2_v1` started 22 s later with `md_bplus` | 0 min | none yet | 28.7 GiB |
| `build_c2_v1` | `da27b39c` | `md_bplus` (none in `dual.rs`) | built, `ssolve` bug (below) | 8.7 min | 3.8 GiB | 25.1 GiB |
| `build_c2_v2` | `1600d59a` | `md_bplus` | built, `psolve` bug (below) | 8.1 min | 3.8 GiB | 25.3 GiB |
| `build_c2` | `1600d59a` | `md_bplus` | built, the build of every row below | 8.3 min | 3.8 GiB | 25.1 GiB |

Over the forced-inline multidouble, rustc's summed RSS reached 22.1 GiB at 6.8 min and 26.0 GiB at 14.8 min without finishing,
and I stopped each by hand (no memory guard kills anything here). Over `md_bplus` the same compile peaks at 3.8 GiB. The `try`
dirs have no `exit.txt`. `md_B51` and `md_bplus` are plain copies on the machine (no `.git`): the count of `inline(always)`
in their `dual.rs` is what tells them apart.

## The check that found two bugs (`checks/`)

`hp/tangents_check.py` runs form S's Jacobian with n = 2, 4, 8 tangents against n = 1 (bitwise), the Newton step against the
generic multisolver step on one tangent, the control (`mutate` 25) and the refusals, at S13 (D 1291), ks 120, 4 threads. Its
first runs failed at 2 parts, and the failures were real:

| file | build | what it shows |
|---|---|---|
| `tangents_check_S13_ks120_t4_old_combined.txt` | `build_c2_v1` | first run, the check printing the Jacobian and the step on one line: FAIL at n = 2, 4, 8; exit 143 |
| `tangents_check_S13_ks120_t4_v1_ssolve_one_tangent.txt` | `build_c2_v1` | the same, split: Jacobian FAIL, `dz` FAIL, pivots FAIL, `F` PASS. `ssolve` (form_s.rs) read one tangent in its 240 columns |
| `tangents_check_S13_ks120_t4_v2_psolve_one_tangent.txt` | `build_c2_v2` | after the `ssolve` fix, still FAIL: `model::psolve` read one tangent in the 16 odd horizon columns 545 to 575 |
| `tangents_check_S13_ks120_t4_2and4parts.txt` | `build_c2` | after both fixes: 2 and 4 parts, every Jacobian and step PASS, the control differs |

The control (`mutate` 25) differs in every file, and the refusals pass in every file. `build_c2`'s 2-part section took 10.7, 9.2 and 10.0 s for n = 2, 4, 8 against 11.3 s for n = 1; the
4-part section 129.9 and 121.3 s for n = 2 and 4 against 147.4 s (the machine was shared, see above). The 8-part section of
the first runner (`i1119-c2-rows4`) was stopped by hand 49 min in so that t56 could run timed jobs (the first line of
`status.log`); an octo Jacobian at ks 120 takes over an hour. The same section at ks 30 was started by hand at 20:11 UTC (`scripts/run_check8.sh`,
`check8 start` in `status.log`, output `tangents_check_S13_ks30_t4_8parts.txt` in the raw copy on dh370) after the bit rows;
the second runner ended with `rows2 stopped 19:52:53` because I set `raw/STOP_c2` during its last row, to keep this check
off the machine while t58 timed jobs. It ended with exit 0 at 22:42:52 UTC (`check8 done`; `checks/tangents_check_S13_ks30_t4_8parts.txt`): `D 1291 ks 30 threads 4, size 577: PASS`.
The 8-part section has n = 2 only (`Oun<2>`): the n = 2 Jacobian is bitwise the one tangent's, the control (`mutate` 25) differs,
2 columns in flight give one tangent bitwise and refuse 2 tangents, and 3 tangents are refused at 2 parts. I paused the process with
SIGSTOP while t58 timed jobs and resumed it with SIGCONT at 21:28:51 (`check8 resumed`), so the printed 4167.0 s of the n = 2 row
includes the pause and is noise.

## Bit rows (`bits/`, `status.log`)

`scripts/bits_c2.sh` hashes the residual and the Jacobian of form S with `HP_HORIZON_RELAXED=1` for the sets below with n
tangents per evaluation and compares the hashes to step 3's (`scripts/bits_rx/`: the reference hashes of step 3's win build at
4 threads; the hashes do not depend on the thread count, so every thread count compares with the same file). `scripts/queue_c2.txt` is the list
(threads, n, set). One row is `<set>_t<threads>_n<n>.{txt,json,cmp}`: the run's output, its hashes, the comparison.

| set | state, ks | parts | reference | rows |
|---|---|---|---|---|
| `dd_S13` | D 1291, ks 300 and 600 | 2 | `rx_win_S13_j2.json` | n = 1, 2, 4, 8 at 4, 10 and 1 threads |
| `qd_S13` | D 1291, ks 300 and 600 | 4 | `rx_win_S13_j4.json` | the same |
| `dd_S66` | D 6666, ks 400 | 2 | `rx_win_S66_j2.json` | the same |
| `qd_S66` | D 6666, ks 400 | 4 | its own n = 1 row at 4 threads (`bits_rx` has no qd hash at D 6666) | the same |
| `mut_dd_S13`, `mut_qd_S13` | D 1291 | 2, 4 | `rx_win_S13_j2.json`, `_j4.json` | `mutate` 25 at n = 2 and n = 8, 4 threads: must DIFFER |

Result (`status.log`, `bits_c2 done, fail=0` at 19:52 UTC): 48 rows SAME and no row DIFFERs. The 48 are the 4 sets with n = 1, 2, 4, 8
at 1, 4 and 10 threads. 36 of them (`dd_S13`, `qd_S13`, `dd_S66`) compare with step 3's hashes, 11 (`qd_S66`) with the row
`qd_S66_t4_n1`, and that row is the reference itself. The 4 mutation rows (`mut_*`, `mutate` 25) differ, as they must.

The line `bad set n set` in `status.log` is the queue's header comment read as a row; it ran nothing. The `qd_S66_t4_n1` line
compares the row with itself: it is the reference, not a check. The qd kernel at D 6666 is therefore tied to its own n = 1
row at 4 threads and not to a step 3 hash; the n = 1 rows at 10 and 1 threads and the n = 2, 4, 8 rows compare against it. The
arm64 (NEON) rows of the D 1291 sets are on the macbook-air-m3.

`status_old.log` is the first runner's log (`run_c2_rows.sh`): the check ended with exit 143 at 10:12:40 (build `v1`'s first
run), `raw/STOP_c2` existed, so the queue ran no row, and the runner ended.

## Files

```
README.md
status.log, status_old.log   runners' logs (bit rows, the 8-part check's exit)
scripts/                      bits_c2.sh, queue_c2.txt, run_c2_rows.sh, run_c2_rows2.sh, meas/ (ks_bits.py, compare_bits.py), bits_rx/
logs/                         the six builds
checks/                       tangents_check outputs
bits/                         one .txt/.json/.cmp per row
```
