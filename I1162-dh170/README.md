# I1162-dh170: the D 20000 h13 stage from the extrapolated start P (#1162 task 1)

Machine: dh170 (Fedora 45, i7-7700, 8 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1162
(criteria: comment 7389877563; commands: comment 7391958693).

Run: `form_s.py release_ls` from `I1163-mm5/stageA/P20000.npz` (sha256 c9544ffced6fd9b7b5120b04345b6adc0778db28a47e253dfaa00ee88746dd74)
with the stored D 20000 NK tail's flags and the preconditioner `I1098-mm5/ladder/D20000/tail_nk/release_ls_h13_D20000.0000_step_pc.npz`
(sha256 f22f15306c5743f9a1438efd786f78253c47bc4f6355830cb0afee748ac7305f; layout hash equal to P's, 1bb1d1ef…; formed at T's h13 outer 1, 2026-11-29 11:59 UTC).
Code: hp at 16166226 (worktree `~/Source/choptuik-nk16166226`, venv `~/Source/venv-nk16166226`).

Pass criteria (from the issue, written before the run):

| check | pass |
|---|---|
| C1 | rc 0, h13 released |
| C2 | released Delta equal to the stored tail_nk's h13-released Delta within 1e-25 |
| C3 (the question) | outers at most 2 and NK products at most 0.54 x T's; seconds are information only |

Stop conditions: the build fails (90 min cap); no "preconditioner loaded" in the first rls.log lines; any outer step whose |F| falls by less than 10x. Run cap 24 h.

Files: `tailP/` the run's output (rls.log, nk.jsonl, release_ls.jsonl, states).

## Result so far: stopped at the build (stop condition 1)

The build of hp at 16166226 (`build.sh` as written, nice 10, fat LTO, one codegen unit, 8 jobs) was **killed by the kernel
OOM killer** at 2026-12-03 21:04:58 UTC, 9 min 19 s after it started (20:55:39 UTC). The `_hpkernel` rustc went
3.9, 8.0, 14.6, 16.8, 18.8, 21.9, 25.8 and 27.9 GB at one-minute samples from 20:57:07 to 21:04:07 UTC, with MemAvailable falling to
1.2 GB and 6.7 GB in swap (unit memory peak 27.9 GB of 31, zram swap 8 GB). Unit result `oom-kill`; the wrapper was killed, so
`build.log` has no "build rc" line. Nothing else on the machine was running. The run from P was not started.

Files: `build/build.log`, `build/build_mem.log` (one line per minute: rustc RSS, its peak, MemAvailable),
`build/unit_status.txt`, `build/unit_journal.txt`, `build/venv.log`, `build/wait_build.sh`.

The waiter script watched only for the "build rc" line, which a killed wrapper never writes, so it ran to its 90 min cap
(22:26 UTC) instead of ending when the unit failed. The failure itself was at 21:05 UTC.

`tabulate_P_vs_T.py` (the comparison and C1-C3 checks) is ready; `--selftest` exits 0.
