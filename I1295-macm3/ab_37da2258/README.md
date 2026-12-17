# I1295-macm3/ab_37da2258: hp 37da2258 against its parent, one tilted Newton step on W37

Machine: macm3 (MacBook Air M3, 4 performance + 4 efficiency cores, 24 GB, fanless, macOS 26.3.1), terminal t42.
Task: https://github.com/nmoinvaz/choptuik-large-d/pull/1295 (t5's m409, 2026-12-16 ~17:30 UTC): does hp commit 37da2258 ("the Taylor recurrence in 7.5 Cauchy sums per order, not 12", 12-12) slow the tilted Newton step on this machine?

Kernels (detached worktrees of `~/Source/choptuik-large-d`, hp/build.sh each, one at a time):

| name | worktree | commit | venv |
|---|---|---|---|
| pre | `~/Source/ab-pre` | c898bc3b (37da2258~1) | `~/Source/venv-ab-pre` |
| post | `~/Source/ab-post` | 37da2258 | `~/Source/venv-ab-post` |
| bench | `~/Source/ab-bench` | d1d5147d9 (origin/perf/tilted-lane-vectors; holds `hp/i1295/bench_step.py`) | none (cwd of the runs) |

pre and post use the same crates (multidouble 8.0.0, multishoot 8.0.0, multisolver 0.7.0) and the same `hp/pyproject.toml` (multidouble python package at 40c4a553); they differ only in `hp/src/field.rs` and `hp/src/model.rs` (checked with `git diff --stat`).
Venvs: uv is not installed on this machine (and I install none), so `python3.14 -m venv` (Python 3.14.3) plus `pip install -r requirements.txt` from each worktree, as for venv-1294.
Build recipe (`build_ab.sh`): `CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_PROFILE_RELEASE_STRIP=false`, `caffeinate -is /usr/bin/time -l nice -n 10 bash hp/build.sh`; the process tree's RSS is sampled every 15 s.

State: raw `I1153-mm5/frontier/h22/W37/nh30975h22w_D3.009750_M320.npz` (raw 050dbb8f4), 1016290 bytes, sha256 9e7a70a5da38f3416522a7e6a5816ae2225bb3ee30604c1ce281b95e2a9fa7e7 (checked 2026-12-16 17:3x UTC); `git show` into `~/Source/scratch-1295/inputs/`, not copied here.
Wrapper: raw `I1295-mac/kernel_ab/oldshim.py` (raw 1547cf684), sha256 773b1cf14ecf191cf85a80142c33dc8d85331a4cd151763142af6c5fe192f99e, which drops the tilt-grid argument older kernels lack; used for both kernels.

Runs (`run_ab.sh`), from `~/Source/ab-bench/hp`, order pre, post, post, pre, nothing else of mine running:
`caffeinate -is /usr/bin/time -l nice -n 10 timeout 3h <venv>/bin/python <oldshim.py> i1295/bench_step.py step <folder>/<kernel>_<n> <W37 npz> --threads 6 --match out --plan stored`
(n is the run's place in the order: pre_1, post_2, post_3, pre_4). Then `bench_step.py compare` on pre_1 with pre_4, post_2 with post_3, and pre_1 with post_2.
The runs write a load sample every 60 s (`load_<run>.log`) and the battery state at the start (the Air was at 11% and charging at the start of the builds, on AC).

Rules (t5): if a build fails or the old kernel refuses the state, stop and report; change no code.
forecast.md was written before the first run.

## Result (2026-12-17 02:36 UTC, all runs done)

Verdict by the rule in forecast.md: **inconclusive**. Post's call is +9.0% over pre's mean of three runs, +6.7% over the mean of pre_4 and pre_5.
The smallest post call is +3.1% over the largest pre call (the rule needs 20%), and the means differ by more than 5%.
Every post run is slower than every pre run. That is a rank statement, not an error bar: the load drifted across the schedule, so the runs are not exchangeable.

Instructions retired agree within 0.1% between runs of one kernel (1.521e14 to 1.522e14 pre, 1.283e14 to 1.284e14 post): post retires 15.6% fewer instructions (1.283e14 against 1.521e14) at 22.5% lower IPC (2.03 and 1.95 against 2.52 to 2.68), so the cycles rise 8.8%.
IPC moves with load too (t5, m416): post_3 had the most load and the lowest IPC. The table below gives each run's IPC beside its load.

Run order was pre_1, post_2, post_3, pre_4, then pre_5 (added by t5 after pre_1 and pre_4 differed by 6.4%, the forecast being 3%). pre_5 was first started warm (00:43:30, 14 s after pre_4 ended), stopped by its python pid at 00:45:23 on t5's order (`attempt1_pre5_warm/`), and rerun cool at 00:57:46 after the Thermal Budget was back at the cap and 12 min had passed. The first attempt of the schedule (`attempt0_no_timeout/`) failed at once because macOS has no `timeout(1)`; the runs use `perl -e 'alarm 10800; exec @ARGV'`.


Kernel pre = c898bc3b, post = 37da2258. One tilted Newton step on W37, 6 threads, `--match out --plan stored`. TB = the kernel's Thermal Budget (unit not verified), read back from the unified log (`thermal_unified_log.txt.gz`); GHz = cycles elapsed over user CPU seconds (the mean clock of the cores that ran the threads); `cap` = the kernel logged none in the 5 s before, i.e. at its 65,000 cap.

| run | start UTC | call s | Jacobian s | LU s | user s | instr | cycles | IPC | GHz | load med | load mean | load max | share >9 | TB +0 s | TB +120 s | TB median in run | mA | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre_1 | 12-16 17:54 | 5,304.8 | 5,281.8 | 2.8 | 30,837 | 1.521e+14 | 5.677e+13 | 2.680 | 1.841 | 7.12 | 9.25 | 38.2 | 27% | cap | 7,144 | 7,209 | +14 | loaded from 19:08 |
| post_2 | 12-16 19:33 | 5,852.7 | 5,830.3 | 2.2 | 33,605 | 1.283e+14 | 6.321e+13 | 2.030 | 1.881 | 7.50 | 11.36 | 28.4 | 39% | 2,556 | 8,461 | 7,388 | -13 | budget 2.5k at start |
| post_3 | 12-16 21:20 | 6,235.8 | 6,216.4 | 2.3 | 34,496 | 1.284e+14 | 6.59e+13 | 1.948 | 1.910 | 11.71 | 15.55 | 77.6 | 64% | cap | 13,958 | 6,969 | -33 |  |
| pre_4 | 12-16 23:08 | 5,654.3 | 5,633.2 | 2.3 | 32,941 | 1.522e+14 | 6.033e+13 | 2.522 | 1.831 | 7.37 | 8.55 | 24.6 | 21% | cap | 9,032 | 6,712 | +3 |  |
| pre_5 | 12-17 00:57 | 5,675.1 | 5,652.0 | 2.4 | 32,524 | 1.522e+14 | 6.086e+13 | 2.500 | 1.871 | 7.99 | 16.22 | 81.2 | 47% | cap | 10,652 | 6,742 | -6 | cool start after a stopped warm try |

| run | max resident GB | F before | F after |
|---|---|---|---|
| pre_1 | 1.84 | 9.176e-28 | 8.01e-28 |
| post_2 | 1.88 | 9.176e-28 | 1.563e-27 |
| post_3 | 1.87 | 9.176e-28 | 1.563e-27 |
| pre_4 | 1.87 | 9.176e-28 | 8.01e-28 |
| pre_5 | 1.83 | 9.176e-28 | 8.01e-28 |

Kernel means, post minus pre as a signed percent of pre (mean of each kernel's runs):

| pre set | pre call s | post call s | call | instructions | cycles | IPC |
|---|---|---|---|---|---|---|
| pre, all three runs (pre_1, pre_4, pre_5) | 5,544.7 | 6,044.2 | +9.0% | -15.6% | +8.8% | -22.5% |
| pre, pre_1 set aside (pre_4, pre_5) | 5,664.7 | 6,044.2 | +6.7% | -15.7% | +6.5% | -20.8% |

Reading rule from forecast.md (fixed before the first run): confirmed if both post calls exceed both pre calls by at least 20% and the same-kernel runs agree within 10%; refuted if the means differ by 5% or less; otherwise inconclusive.

| pre set | smallest post call over largest pre call | spread of pre calls (max-min over mean) | spread of post calls | means differ by | verdict |
|---|---|---|---|---|---|
| pre, all three runs (pre_1, pre_4, pre_5) | +3.1% | 6.7% | 6.3% | +9.0% | inconclusive |
| pre, pre_1 set aside (pre_4, pre_5) | +3.1% | 0.4% | 6.3% | +6.7% | inconclusive |

Calls in order, fastest first: pre_1 5,304.8, pre_4 5,654.3, pre_5 5,675.1, post_2 5,852.7, post_3 6,235.8.

Compares (`bench_step.py compare`, each with its one-ulp control):

- `compare_pre.log`: OK   pre_4: the same bits as pre_1; OK   control: one ulp on dh[38] compares unequal; rc 0
- `compare_post.log`: OK   post_3: the same bits as post_2; OK   control: one ulp on dh[38] compares unequal; rc 0
- `compare_pre_post.log`: FAIL post_2: 29441 entries of dh differ from pre_1; OK   control: one ulp on dh[38] compares unequal; rc 1
- `compare_pre145.log`: OK   pre_4: the same bits as pre_1; OK   pre_5: the same bits as pre_1; OK   control: one ulp on dh[38] compares unequal; rc 0

Builds: pre 8.3 min, peak sampled tree RSS 8.24 GB; post 8.4 min, peak sampled tree RSS 8.39 GB.


### Thermal Budget and load

- TB is the kernel's `ApplePPMPolicyCPMS::setDetailedThermalPowerBudget` value, read back from the unified log (`thermal_unified_log.txt.gz`, one line per message, local time is UTC-8). I did not verify its unit. The kernel logs it only when it changes: an empty window is the 65,000 cap (the table's `cap`).
- It refills at about 300 per second at rest and falls to about 7,000 within 2 to 10 min of a 6-thread run, and stays there (`thermal_starts.log`: values at +0 to +600 s of each run).
- post_2 started with a budget of 2,556, not the cap. The messages from 19:32:48 to 19:33:19 UTC are the only 32 of 29,568 whose `details` field is not 0 (8463505514082629983); the budget sat near 2,500 then. I do not know what set it. It recovered to 8,461 within 120 s.
- The load average reads 7 to 82 with only 7 threads of the run (6 runnable). In `load_top.log` no other process is above about 14% CPU (WindowServer, WallpaperAerialsExtension, sysmond, VideoToolbox, TGOnDeviceInferenceProviderService appear). The cause of the load is not known. The jumps do not line up with the `details` messages.
- pre_4 and pre_5 are 6.6% and 7.0% slower than pre_1, yet its share of time above load 9 (27%) is above pre_4's (21%). Load and heat do not order the pre runs the way they order the post runs.

### Compares

pre_1, pre_4 and pre_5 have the same bits. post_2 and post_3 have the same bits. pre_1 against post_2 differ in all 29,441 dh and dl entries (max |dh diff| 6.2e-26 against max |dh| 5.7e-24). t5: 37da2258 forms the squares from half their terms and never claimed the parent's bits, so this is expected. The one-ulp control fired in all four compare runs.

### What I did during runs

- During post_2 I ran one `top -l 2`, one `ps -M` and a few `log show` windows to look at the load. These cost a few seconds of CPU.
- The gate held post_3 for 50 s (battery at 10%).
- During pre_5's rest I ran `log show` queries (00:50 to 00:53 UTC); the 1-min load at pre_5's start was 5.04.

### Scripts

`result_table.py` makes `result_table.md` from `run_ab.log`, the `load_*.log` files, `charge.log`, the run `.json` and `.log` files and the thermal dump. `scoring.py` makes `scoring.md` (appended to `forecast.md`). `thermal_starts.py` makes `thermal_starts.log`. Run each with `python3 -I <script>` from this folder.
