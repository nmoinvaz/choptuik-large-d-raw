# I1119-mac step 4: cut 1 keeps the bits, and the arithmetic for cut 2 at the far points

Raw data and scripts for #1119 step 4 from the Mac (MacBook Air M5, `Darwin 27.0.0`, arm64), written 2026-11-30. One run
at a time, nice 10 to 19. Cut 1 is `--cols_in_flight` (hp `wip/i1119-mem`, commit `de60fa06`); cut 2 is `Dun<N>`/`Qun<N>`
tangents (commits `3e6c2780`, `a78c65cb`, `14b67244`). The memory rows of step 4 are on the macbook-air-m3 (`../../I1119-macbook-air-m3/`)
and the bit rows of cut 2 on dh370 (`../../I1119-dh370/step4/`).

## Cut 1: hashes with C columns in flight against step 3's hashes

`scripts/bits4.sh` and `bits4q.sh` (`ks_bits.py`, `compare_bits.py`) hash the residual and the Jacobian of form S with
`HP_HORIZON_RELAXED=1` for C = 0, 1 and 4 and compare them to step 3's stored hashes (`rx_win_S13_j2.json` ks 300 and 600,
`rx_win_S13_j8_t1.json`, `rx_win_S66_j2.json` ks 400, from the reference build at 4 threads; the hashes do not depend on the
thread count, so 1 and 10 threads compare against the same file; the files are in `bits_ref/`, the scripts read them from a
scratch directory `bits_rx`). Build: `scripts/build_mac.sh`, hp `de60fa06` over multidouble
`c7ef0af4` (5.1.0), `cut1_build.log`. Rows are `cut1_bits/<state>_j<parts>_t<threads>_c<C>.{txt,json,cmp}`, all 19 SAME:

| state | parts | threads | C compared |
|---|---|---|---|
| S13 (D 1291) | 2 | 1 | 0, 1, 4 |
| S13 | 2 | 4 | 0 |
| S13 | 2 | 10 | 0, 1, 4 |
| S13 | 8 | 1 | 1, 4 |
| S13 | 8 | 4 | 0 |
| S66 (D 6666) | 2 | 1 | 0, 1, 4 |
| S66 | 2 | 4 | 0 |
| S66 | 2 | 10 | 0, 1, 4 |
| S66 | 8 | 1 | 1, 4 |

The matrix was trimmed for time (one 1-thread row is about 10 min; the whole matrix is about 13 h at 4 threads). Not run: S13
8 parts at 10 threads, S66 8 parts at 10 threads and at 4 threads with C > 0, and S13 8 parts at 4 threads with C > 0.
`S66_j8_t1_c4` finished last, after the verdict of #1119 was posted: SAME, 14435 s for the 1-thread row. `S66_j8_t10_c1.txt`
is empty: it is the row the first, larger runner (`bits4.sh`, exit 143) had started when it was stopped. The chunked Jacobian
and the Newton step at 4 threads are covered by `hp/cols_in_flight_check.py` (`cut1_check/S13_ks300_t4.txt`, S13 ks 300, 4
threads): C = 1, 2, 4, 8, 33 and 34 at 2 and 4 parts and C = 1 at 8 parts, columns, Jacobian and Newton step bit for bit against
C = 0, and the control (`mutate` 58) differs, all PASS. `cut1_check/S13_ks300.txt` is the first run of the check at 1, 4 and 10
threads: its 2-part rows PASS, then the control's Newton step raised `singular or non-finite pivot at column 576` (the check,
not the kernel, was wrong; fixed before `S13_ks300_t4.txt`), so the 4-part and 8-part rows are only in the 4-thread run.

Controls (`scripts/ctl4.sh`, S13 ks 300 and 600, 2 threads, 2 parts, against `rx_win_S13_j2.json`, `cut1_controls/`):

| control | C | wanted | got |
|---|---|---|---|
| `FS_MUT_ZREC` (53) | 1 | DIFFER | DIFFER |
| `FS_MUT_RELAX_DROP` (56) | 1 | DIFFER | DIFFER |
| `FS_MUT_CHUNK_DROP` (58, the last chunk's columns left out) | 1 | DIFFER | DIFFER |
| `FS_MUT_CHUNK_DROP` (58) | 0 | SAME | SAME |

## Cut 1: model of the horizon columns' peak

`scripts/cut1_model.py` reads the two allocator profiles of the macbook-air-m3's `cifhz` rows (S20, ks 21000, two threads, two
horizon columns, 8 parts, C = 0 and C = 1) and tabulates peak = shared + min(C, T) x per column at T = 8 (`cut1_model.txt`):
per column 1408 MiB = 68.7 KiB per order, shared 554 MiB = 27.0 KiB per order, C = 1 -41.8% peak, +9.5% time.

## Cut 2: checks on the D 229.05 state of #903

hp `de60fa06` over multidouble `7b451ab` (5.1 plus the review fixes of #219, `cut2_checks/env.txt`, `build_chk.log`),
`scripts/run_chk.sh`, 3 threads, stored plan, ks 240:

- `jac_tangents_check.py` (`cut2_checks/jac_tangents.log`): octo two-tangent Jacobian with n = 2, 4, 8 against n = 1, 0 entries
  differ; the Newton step with n = 8, 0 entries or pivots differ; the control (n = 4, tangents reversed) differs in 655360
  entries; 313.0 s at n = 1, 198.3 s at n = 8 (1.58x). PASS.
- `jet_by_order_check.py` (`cut2_checks/jet_by_order.log`): 6 of 6 orders the same bits, the controls fire. PASS. The venv's
  Python multidouble (0.1.0) lacks `QDLu`, `od_add_dd` and `od_axpy`, so this one ran on `python/` built from the #219 tree
  (`jet_by_order_importerror.log`, `jet_by_order_odimport.log` are the failed imports).

## Cut 2: memory at the far points and cut 1 + cut 2 at D 100000 (predictions)

`far/far_points.py` and `far/compose.py`; text as posted on #1119 in `far/issue_far_points.md` and
`far/issue_decision_compose.md`. Nothing in `far/` was run at those sizes. `far/prediction_compose_d100000.txt` was written
2026-11-30 15:42 UTC, before the macbook-air-m3's C = 1 and C = 2 rows at ks 21000 finished. Inputs: the n = 4 extra of
46.7 KiB per order per thread (qd, D 1291, ks 2400, 4 threads, macbook-air-m3), the bases of the coordinator (dh170 12.18 GB
cgroup peak at D 10000, dh610 24.43 GB cgroup and 20.73 GB RSS at D 32000, win2 peak commit 81.8 of 108.0 GB and 56.62 GB working
set at D 100000, mm5 not measured), step 3's qd fit (`../../I1119-win2/README.md`).
