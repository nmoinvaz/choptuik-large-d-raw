# I1119-macbook-air-m3: cut 1 halves the dd Jacobian's peak at D 20000 with one column in flight; cut 2's extra tangents cost memory per thread

Raw data for #1119 step 4 on macbook-air-m3 (Apple M3, 8 cores, 24 GB, macOS 26.3.1), 2026-11-30. One run at a time,
nice 10, two or four threads, one run per row, no timing matrix. Cut 1 is `--cols_in_flight` (C, hp commit `de60fa06`); cut 2 is
the `Dun<N>`/`Qun<N>` tangents (n columns of a block from one evaluation, hp commit `14b67244`). Peaks are the allocator
profile's (`--features memprof`: allocations of at least 1 MiB, plus the live bytes under 1 MiB), `HP_HORIZON_RELAXED=1`.
Bit rows for cut 1 are on the Mac (`../I1119-mac/step4/`), the x86 bit rows of cut 2 on dh370 (`../I1119-dh370/step4/`).

## Build

Both builds: `maturin build --profile dev-o1 --features python,memprof`, `RUSTFLAGS=-C target-cpu=native`, 4 jobs, nice 10,
rustc 1.99.1, maturin 1.16.0. The Python is t58's venv under `~/Source/i1122`, run only.

| build | hp | multidouble | script | log |
|---|---|---|---|---|
| cut 1 | `wip/i1119-mem` at `2754a60e` plus the cut 1 patch (`cif.patch`, commit `de60fa06`) | `bc526d4f` (`test/inline-relax-window`: A's inlining and `Relaxed::release_below`) | `scripts/build_air.sh` | `logs/build_cif/` |
| cut 2 | `src/` and `python/` identical to commit `14b67244` (`diff -r`; the build env records `de60fa06` plus the uncommitted cut 2, rsynced from the Mac) | local merge `1c75555` (5.2.0 / `70ef52d` with B+'s relaxed forced inlines), `[patch]` to a path | `scripts/build_air_c2.sh` | `logs/build_c2/` (702 s, max RSS 6.35 GB) |

The cut 2 `Cargo.toml` differs from the commit's in the one `multidouble` line (a path to `md_bplus`, not the git rev `70ef52d`).
`logs/build_cif/` records the last invocation of the build job, not the compile: launchd restarted the finished job and the rerun
took 1.75 s. The compile log is lost. `logs/build_cif_killed1/` and `killed2/` are two builds that died with the session that
started them (`hc exec` children end with it; `launchctl submit` does not).

## Cut 1: columns in flight

Whole octo Jacobian (`scripts/air_a1.txt`, D 1291 = S13, ks 2400, 8 parts, `--threads=2 --jac=8 --tangents=1`, all columns, C
horizon columns in flight):

| C | Jacobian s | Jacobian peak MiB | residual peak MiB | max RSS GB |
|---|---|---|---|---|
| 0 (today's kernel) | 4482 | 404.3 | 148.6 | 0.49 |
| 1 | 4782 | 259.8 | 148.6 | 0.37 |
| 2 | 4408 | 431 | 148.6 | not recorded |

C = 1: -35.7% peak, +6.7% seconds. C = 2 equals the thread count, so two columns run at once as at C = 0 and nothing is saved;
its peak is 7% over C = 0's, which I did not investigate. The C = 2 row has no JSON and no `time` file (see Disk event); its
numbers are the lines of `out/cifj_S13_t2_ks2400_c2.txt`, with the peak rounded to MiB.

Two octo horizon columns (544 and 552) at D 20000 = S20, ks 21000, `--threads=2` (`scripts/air_a3.txt`, `ks_memcols.py`):

| C | peak MiB | seconds | max RSS GB |
|---|---|---|---|
| 0 | 3371.0 | 1288 | 3.66 |
| 1 | 1962.7 | 1410 | 2.17 |

-41.8% peak, +9.5% seconds. Per column 1408 MiB = 68.7 KiB per order, shared 554 MiB = 27.0 KiB per order
(`../I1119-mac/step4/scripts/cut1_model.py` reads these two JSONs).

dd Jacobian at D 20000 (S20, ks 21000, residual in 8 parts, Jacobian in 2, `--threads=4`; C = 0 from `scripts/c2/air_c2_a2.txt`,
C = 1 and 2 from the trimmed list `air_c2_b1.txt`), one tangent:

| C | Jacobian peak MiB | residual peak MiB | Jacobian s | row s | max RSS GB |
|---|---|---|---|---|---|
| 0 | 1999.9 | 1386.9 | 3650 | 3929 | 2.22 |
| 1 | 1000.0 | 1352.9 | 3693 | 3989 | 1.63 |
| 2 | 1382.0 | 1396.9 | 3435 | 3719 | 1.64 |

C = 1: -50.0% peak, +1.2% Jacobian seconds (the residual, which C does not touch, differs by +6.5% between the two runs, so
the seconds difference is inside the spread). Fit to C = 0 and C = 1: 333.3 MiB per thread's column (16.3 KiB per order), shared
666.7 MiB (32.5 KiB per order). The C = 1 profile has 11 allocations of 20.51 MiB on one thread where C = 0 has 44 on
four, and C = 2 has 22 on two.
C = 2: -30.9% peak, -5.9% Jacobian seconds. Its peak is 49 MiB (3.7%) above the line through C = 0 and C = 1, and its seconds
are below C = 0's while C = 1's are above: the order is the spread of one run each (the residual, which C does not touch, reads
278.2, 296.3 and 283.8 s).

Predictions written before the rows finished (`predictions/`):

| row | predicted | measured |
|---|---|---|
| C = 1 peak MiB | 794 (-60%) | 1000.0 (-50.0%) |
| C = 1 Jacobian s | 3900 to 4000 | 3693 |
| C = 2 peak MiB (from the two measured rows) | 1333 (-33.3%) | 1382.0 (-30.9%) |
| C = 2 Jacobian s | 3650 to 3750 | 3435 |

The first prediction scaled step 3's qd and octo per-thread costs to dd (19.6 KiB per order per thread, shared 17.7); the measured
per-thread cost is 16.3 and the shared part 32.5, so the table was off by 26% at C = 1. Its alternative, that the Jacobian's profile
holds the residual's 1387 MiB so C = 1 cannot go below it, is refuted (1000 < 1387). The C = 2 prediction, made from the
two measured rows, is 3.7% under the measured peak; its alternative (1000 to 1100, the peak on a phase C does not touch) is
refuted too.

## Cut 2: tangents per evaluation

Peak and Jacobian seconds, `--threads=4`, one run each. The dd S20 rows (n = 1, 2) ran from `scripts/c2/air_c2_a2.txt`; t5 then
trimmed the lists, and the others ran from `air_c2_b1.txt`. `air_c2_a1.txt` (the full D 1291 list) never started:

| precision | state, ks | n | Jacobian peak MiB | Jacobian s |
|---|---|---|---|---|
| dd | S13 (D 1291), 2400 | 1 | 247.3 | 134 |
| qd | S13, 2400 | 1 | 480.9 | 567 |
| qd | S13, 2400 | 2 | 720.0 | 501 |
| qd | S13, 2400 | 4 | 919.0 | 454 |
| qd | S13, 2400 | 8 | 1567.8 | 466 |
| dd | S20 (D 20000), 21000 | 1 | 1999.9 | 3650 |
| dd | S20, 21000 | 2 | 2679.7 | 3682 |

Extra over n = 1, per order per thread (peak difference x 1024 / (4 x ks)): dd n = 2, 679.8 MiB, 8.29 KiB; qd n = 2, 239.1 MiB,
25.5 KiB; n = 4, 438.1 MiB, 46.7 KiB; n = 8, 1086.9 MiB, 115.9 KiB. This is where `../I1119-mac/step4/far/` takes its far-point
table from (n = 4 at 46.7 KiB). The extra was measured at four threads only, so its split between per thread and shared is not
separated.

`c2/prediction_before_qd_rows.md` (15:00 UTC, before any qd row ran) predicted +155, +466 and +1088 MiB over n = 1 for n = 2, 4, 8;
measured +239 (+54% of the predicted increment), +438 (-6%), +1087 (-0.1%). The dd n = 4 and n = 8 rows at ks 21000 were dropped
(t5) and are predictions only, 4039.3 and 6758.5 MiB. `out/stopped_by_hand/` holds the partial files of the n = 4 row, stopped
after 21 min. The 8-part section of `tangents_check.py` was stopped by hand after 58 min (an octo Jacobian at ks 120 takes about
an hour; `c2/tangents_check_8part_stopped.txt`); its 2- and 4-part sections finished.

Bits on arm64 (NEON) at 4 threads against step 3's x86 hashes (`c2/status.log`, `c2/bits/`, `scripts/c2/bits_c2_air.sh`): S13 dd n =
1, 2, 4, 8 and qd n = 1, 2, 8 all SAME, the controls (`mutate` 25) at dd n = 2 and qd n = 8 differ, `fail=0`. S66 is checked on
dh370. `c2/tangents_check_S13_ks120_t4.txt` (ks 120, 4 threads): 16 lines with PASS and none with FAIL for 2 and 4 parts.

## Step 3 rows (the window build, C = 0)

Moved from dh370's lists to this machine by t5 (`scripts/air_a2.txt`, `air_a3.txt`), one horizon column per thread, `ks_memcols.py`:

| row | parts | threads | ks | peak MiB | seconds | max RSS GB |
|---|---|---|---|---|---|---|
| `rx_hz_win_S50_t1_ks27918` | 8 | 1 | 27918 | 2472.9 | 937 | 2.81 |
| `rx_hz_win_S50_t2_ks27918` | 8 | 2 | 27918 | 4499.7 | 1360 | 4.82 |
| `rxq_hz_win_S20_t1_ks21000` | 4 | 1 | 21000 | 1125.2 | 324 | 1.37 |
| `rxq_hz_win_S20_t2_ks21000` | 4 | 2 | 21000 | 1914.8 | 486 | 2.28 |
| `rx_hz_win_S20_t2_ks51000` | 8 | 2 | 51000 | 7721.6 | 8252 | 8.28 |

Per thread and shared, from the one- and two-thread rows: octo 2026.8 MiB = 74.3 KiB per order and 446.1 MiB = 16.4 KiB shared;
qd 789.6 MiB = 38.5 KiB per order and 335.6 MiB = 16.4 KiB shared.

## Disk event, import failure, units

- The first a1 list ran C = 2 of the octo Jacobian, which exited with 120 after 4438 s at 22:49 local (06:49 UTC): Python's code
  for a failed flush of stdout at exit. The rows after it each exited with 1 after 0 s, and the launchd job restarted the whole
  list every 10 s until I removed it at 23:20 (`logs/status_prof.log` has the repeats; the first line of each repeat reads rows
  already done and is not a run). At 23:20 the volume had 100 MiB free of 460 GB (`df`), and `hc exec --on macbook-air-m3` failed
  with "No space left on device". My files on the machine were 1.6 GB. I do not know what filled the disk, and I deleted nothing
  that is not mine.
- The next list (a3) exited with 1 after 0 s on every row (`logs/a3_import_fail/`, `logs/status_prof_a3_import_fail.log`): the
  disk-full event had truncated `hpkernel/_hpkernel.cpython-314-darwin.so` ("load command content extends beyond end of file").
  I re-extracted it from the wheel in `dist_cif/` and the a3 rows ran after that.
- `ks_mem.py` divides `ru_maxrss` by 1024, and macOS reports bytes, so "maxrss ... MB" in the `.txt` and `maxrss_mb` in the `.json`
  files are KiB. The "max RSS GB" columns above are `/usr/bin/time -l`'s (`*.time.txt`, `logs/status_prof_a3_c2.log`).
- The JSONs are renamed here without the driver's doubled suffix (`_ks21000_ks21000.json` is `_ks21000.json`,
  `_c0_ks21000_t2.json` is `_c0.json`).
- Every row is one run. The seconds are not a timing matrix, and the +1.2% and +9.5% differences are single pairs.

## Files

```
README.md
predictions/   cut 1 predictions (C = 1 and 2) written before the rows
scripts/       lists air_a1..a3.txt, build scripts, ks_mem.py, ks_memcols.py, profair.sh, c2/ (cut 2 lists, runners, bits script)
logs/          builds, status logs, launcher output, a3_import_fail/
out/           one set per row: .json (profile), .txt, .time.txt, .avail.log (memory pressure samples), .err.txt
c2/            bit rows (status.log, bits/), tangents_check outputs, the qd prediction
```
