# I1155-dh370/final: the certificate reruns of #1155 with the final fixed_point_M.py

Machine: dh370 (Fedora Linux, i7-8700, 6 cores / 12 threads, shared with other projects). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1155

Same commands as the folder above (`../run_*.sh`; here `run_*.sh` with RAW pointing at this folder), run from the pinned worktree
choptuik-oldtasks-1155b at 7c461c88 of branch wip/old-tasks-2, where `fixed_point_M.py` has sha256 prefix 2db81976f88a795c. The folder
above ran the file at 34ba84c5 (b91479fd2bd47d05), before the review of #1155 replaced the kmin mutation; no clean-run code path
differs between them. python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4, Python 3.14, nice 10, OMP_NUM_THREADS=1, at most four processes.
Runs 2026-12-03 00:59 to 02:48 UTC.

## Results (all exit codes as expected)

| run | exit codes | against the stored (other machine) run |
|---|---|---|
| M = 1 box h 1e-6: Krawczyk, controls, recheck | 0 | steps equal (303, 320, 46); margins and the outward-rounded zero equal; whole-box radius 7.72e-11 against 7.44e-11 |
| M = 3 box h 1e-8: Krawczyk, controls, d2check, recheck | 0 | margins +1.000 (all four) equal; outward-rounded zero equal; radii differ in the third digit (3.61e-20 against 3.60e-20 in A) |
| M = 5 box h 1e-10 (box run 4820 s): Krawczyk --shrink --hier, controls, d2check, recheck, recheck --mutate | 0, the mutation 1 | margins +0.996 +0.998 +0.889 +0.889 +0.912 +0.911 and the six zero intervals identical to the stored log |
| first-order M = 3 box (A_M.md 6.2): Krawczyk --hier, controls, recheck, export6a | 0; the two mutations 1; start_cover stored rows 1 (as documented), `--rerun` 0, overlap mutation 1 | margins +0.995 +0.997 +0.778 +0.778 against the stored +0.994 +0.997 +0.778 +0.778 |
| lemma 6a(3) at the stored box | 0; partial 0, coords 2 | rho_6a 4.135e-2, equal to the stored run |
| lemma 6a(5) at p^ (input I103) | 0; partial 0, coords 2, swap 0 | rho_6a 2.202e-1 (macm3 I184: 2.121e-1, win2: 2.081e-1; platform-dependent, each below 1) |
| `restamp_*.log`: start_cover_M2.py on the re-stamped boxes of the repository | M5 stored rows 0, M3 stored rows 1 (as documented), both `--rerun` 0, both `--selftest` 0 | the re-stamped boxes are the stored ones with the new hash |

The boxes written here are not byte-equal to the stored ones: the Lohner sets (`sets/Q`, `QV`, `QW`, `cV`, `cW`, `q`, `qV`, `qW`) differ because
numpy's pivoted QR gives another basis on each platform (M = 1: 807 of 991 leaves). The enclosures are valid for any basis; they change
radii in the third digit and nothing quoted at the printed digits except the first-order M = 3 margin above. So the stored boxes were
re-stamped (hash and a `hash_note`, commit f3adabe4 of wip/old-tasks-2) and these reruns are the evidence for the new hash.
`cmp_boxes.py <stored.json> <rerun.json>` lists the differing leaves, hash and timing aside.

Controls of the guards: `fixed_point_guards.log` (solver/proof/fixed_point_guards.sh, exit 0, every verdict as expected) and
`lohner_guard_check.log`.

## start_cover_M2.py on the dh370 rerun box (M = 5)

`run_start_cover_M5.sh` (02:49 to 02:52 UTC): stored rows exit 0 (COVERED), `--rerun` 0, `--selftest` 0, and the six mutations
widen, edge, centre, cauchy, ray, trunc each exit 1. Logs `start_cover_M5*.log`.

## Lemma 6b1(5)

`run_6b1_M5.sh`, from the pinned worktree choptuik-oldtasks-1155c at 79fe3026 (`fixed_point_M.py` 2db81976f88a795c), 2026-12-03
01:04 to 06:05 UTC (ray 2436 s, row 17 pilot, rows 0-16 four at a time, the checks). All 366 discs of rows 0-17 certify
(`cover_M5_cert_row*.log`, 366 lines `ok True`, none `ok False`).

| command | exit |
|---|---|
| `check` | 0: LEMMA 6b_1 CHECK: PASS, 366 tiles, 1188 polar rectangles, 957 links (the stored counts) |
| `check --drop=9,5` | 3 (expected) |
| `check --mutate=g0` | 3 (expected) |
| `c1check` | 0: every planted point inside its set |
| `c1check --mutate=nov` | 3 (expected at h = 1e-18: the planted points equal x^ in doubles, as in I37-macm3) |
| `mutate --j=0` | 0: the wrong-sign mutation certifies 0 of 38 discs of row 0 |

Its data do not record the hash. The first attempt, stopped when the review's item 1 changed the file, is in
`../aborted_6b1M5_b91479fd/`.
