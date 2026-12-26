# #361, third solution at D = infinity: state at 2026-12-26 03:55 UTC

## State

- Task finished and taken by t5. **Not certified yet**: t5 is running it on win2 (terminal `desktop-pc/t90`,
  below-normal priority, venv-i1239, KEEP on drive C): the two `solve` tests, then the four commands.
- Branch `wip/i361-nk-third`, tip `054831d5d` (that last commit is only the report). Worktree
  `C:/Users/nathan/Source/choptuik-361nk3`, clean and pushed.
- Raw folder `I361-361nk3` of choptuik-large-d-raw, pushed. Its sparse worktree here:
  `C:/Users/nathan/Worktrees/choptuik-large-d-raw/I361-361nk3`.
- Outputs `C:/Users/nathan/Source/out-361nk3` (`REPORT.md`, `forecast.md`, `logs/`, `mem/`).
- Nothing of this session is running. No inverse is kept on disk.
- The claim, settings and bounds are in `proof/A_all_third.md`. If the run closes, the note's "Not certified", its
  section 5 and the report's verdict all need rewriting with the run's numbers, and the two controls added to section 6.

## What a good run prints

| command | exit | decisive lines |
|---|---|---|
| `solve` | 0 | `differ ... 0 ok` |
| `solve --mutate=entry` | 1 | millions differ, `FAIL` |
| `inverse` | 0 | `step 0..3` near 1e4, 1e3, 1e-2, 5e-7; `\|A\|` 5.2e17; `ok` |
| `verify --probe=8` | 0 | classes below, `probe passes`, `dd check passes`, `CLOSES` |
| `--mutate=shift` | 1 | huge Y0, `DOES NOT CLOSE` |
| `--mutate=inverse` | 1 | Z >= 1, `DOES NOT CLOSE` |

A control counts only if it prints `DOES NOT CLOSE`. A Python error, or a missing `KEEP/A.npy`, also exits 1.

`verify` classes expected (forecast, `logs/columns_101_103_102.log`):

| quantity | value |
|---|---|
| rounding part | about 0.017 (measured 0.0089, 0.0099, 0.0119 at n 3,844, 5,188, 7,314) |
| block (leaving 0.824 plus rounding) | about 0.84 |
| win_Y, win_c | 0.896, 0.815 |
| farj_Y, farj_c | 0.529, 0.457 |
| farm_Y, farm_c | 0.715, 0.701 |
| Y0 | about 1.7e-25; limit 3.2e-24 |
| Delta | 1.3852986176815 |

`verify` prints each class as it has it, so a bad one shows long before the end. `third.json` is written before the
probe and the dd check, so the bounds survive a crash there. The controls write their records beside CENTRE.

## Check early: right after `inverse`, beside `verify`

`KEEP/v.npz` holds the block's true weights. Both take minutes and at most 1.5 GB. From `solver/inner_conv`:

```sh
python third_361_columns.py CENTRE KEEP/v.npz --blk=101,103,102 --kappa=5,6,16
python RAW/I361-361nk3/scripts/y0est.py . CENTRE 101,103,102:KEEP/v.npz --kappa=5,6,16
```

The first gives every class that needs no inverse, with the column (j, mu) of each (exit 0 if Z < 1); at block
(60, 31, 30) it matches `verify` to 4e-9. Ignore its "rounding part", which is scaled from solution 2. The second gives
`verify`'s Y0 and its largest term.

## If `inverse` fails

- **Dies with no Python error** (access violation, exit 139 or 0xC0000005): OpenBLAS. Check that
  `OPENBLAS_CORETYPE=Haswell` reached the process; a detached launch drops shell exports. The matrix is 3.32 GiB, under
  the 3.44 GiB at which AGENTS.md reports the crash. If it persists, set `OPENBLAS_NUM_THREADS=1` (about 8 h).
- **MemoryError:** Windows needs free commit, not only free RAM: about 31 GB. The `peak` in each `dd:` line is the
  working set, which can be below the commit.
- **Dies midway:** nothing is saved before the end. Empty KEEP and restart. A.npy and Al.npy need 7.1 GB free on C; a
  partial file must be deleted.
- **Ends `FAIL`** (|I - A DF| above 1e-6 after 8 steps): A and Al are still saved. If the value is below 0.5 and was
  falling, run `verify`, which goes on refining from them.
- **Steps stuck above 1:** suspect the in-place solve. Run `solve --n=8000` at the same thread count. The driver before
  the change is `git show 0f83a2575:solver/inner_conv/third_361_run.py` (put it beside `nk_second.py`); it gives the
  same bits and needs about 34 GB.

## If `verify` prints `DOES NOT CLOSE`

| what failed | what to do |
|---|---|
| `dd check FAILS` or `PROBE FAIL` | A real disagreement. Do not loosen a limit; find the column it names. |
| rounding part large (block >= 1) | The inverse is not converged. See the `dd:` refinement lines. |
| win_Y or win_c >= 1 | Block too small there. `third_361_columns.py` gives (j, mu): past j raise J, past mu raise M. |
| leaving class >= 1 | Move kappa_b (the first of `--kappa`): it trades Y columns against c columns. |
| Y0 above (1 - Z)^2 / (4 \|A\| K) | `y0est.py` says where. Block rows: sharpen more (`--series`). Outside: larger box (`--Jc`, `--Mc`). |
| `Delta ... FAIL` | Not expected: two programs agree on omega to 9.6e-31. Check that CENTRE has sha256 a96773da. |

A larger block raises memory as n^2 and needs a new `inverse`. A sharper center at the same block can reuse KEEP: A is
not trusted by the bound, and `verify` refines it if needed.

## Not tested

- `--probe` has not run on solution 3 at any size. It passes on solution 1. Its columns outside the block are held
  against triangle bounds, so a large |A| should not trip it; that is reasoning, not a test.
- Nothing has run at n 21,115, and nothing with more than one thread. Memory is an n^2 fit; the 8-thread times are an
  expectation.
