# I1169-dh170/check5_md680: the cache of modecount_check's check 5 for multidouble 6.8.0

Machine: dh170 (Linux x86-64, AVX2 i7-7700, glibc 2.44). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (t5's order, 4 Dec 2026).

The old cache, `I473-macm3/data/modecount_D30.0688_M64_evals.jsonl` (made on macOS by bfe5fd54), stays where it is. This is the new one beside it, in this task's folder (own-folder-only rule).

- `modecount_D30.0688_M64_evals_md680.jsonl`: the four records that `--regress_n=4` reads from the old file's 544 (`np.linspace(0, 543, 4).round()`), with one float changed. At lambda 4.047931818181818+4.79811235253509i the old file stores pmin `0x1.bd344c627b4f8p-15` (5.3072487179986764e-05), the macOS libm value (F432): through 6.4.0, `clu_logdet` took hypot, ln and atan2 from libm, and macOS's differs by one ulp from glibc's at this pivot. The new file stores `0x1.bd344c627b4f7p-15` (5.307248717998676e-05), which 6.8.0's libm-free routines give on every platform (dh170 Linux here; mm5 with the same routines on 6.4.0, comment 7415411393). The old value is kept in that record's `replaced` field. The other three records, and the other three floats of this one, are the old file's. Use it with `--regress_n=4`: the other 540 records were not formed on 6.8.0.
- `make_evals_md680.py`, `make.log`: how it was made. Nothing is typed in: the changed float is the value that check 5 got on the bump build (`../bump/check_bump.jsonl`, run against the old file), and the script asserts that the run's cached values equal the old file's.
- `run_check5.sh`, `versions.txt`, `run.out`, `check_new.log`, `check_new.jsonl`, `check_old.log`, `check_old.jsonl`, `exit_codes.txt`, `done`: `modecount_check.py --quick` on the state `I609-macm3/states/modecount_state_D30.0688_M64.npz` (`--M=64 --threads=1`), once against the new cache and once against the old one as the control, in parallel on the bump build (16:46:03 to 17:39:48 UTC, 54 min). The build is hp at the commit in `versions.txt` (c93191b2); the PR's commit (154aa4ea) differs from it in text only (`../bump/README.md`).

| cache | exit | check 5, four points | check 5 control (Re lambda one ulp up) | other checks |
|---|---|---|---|---|
| new | 0 | 4 of 4 points equal in all four floats, pmin `...4f7` at the third | 2 of 4 floats equal (fires) | all pass: LU against numpy, M(1.7) bit for bit with its control, real zero, check 6 with its two controls |
| old | 1 | the third point 3 of 4 (pmin `...4f7` against the stored `...4f8`), the other three equal | 2 of 4 floats equal (fires) | the same pass; "1 failed" |

The old cache failing is the control: the new cache differs from it in that one float, and the two logs, with their timings removed, differ only in that point's line and the last lines.
