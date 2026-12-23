# Handover, #1326 on the Surface laptop (written 2026-12-23 17:32 UTC)

Session `choptuik-surface-i1326-me2` (hc t3p), coordinator `nathans-macbook-air-m5-3/t5`, report by `hc send` to it.
Jobs done: D = 2,000 (accepted), part A rates (accepted), part B harmonics at D 2,000 (accepted). Now: part C.

## Part C (t5's brief)

At D 360, 519, 300, 747, 896: win2's h13 state at M 32 resampled to M 48, release 13, 15, 17 (19 only if h17 moves
Delta by more than 1e-14). Stop and tell t5 if h17 moves Delta by more than h15 at any D, or a residual ends above
1e-30. Controls: how much 48 samples alone change Delta, and the first point again from a start moved by 1e-10, which
must return to the same Delta. One table at the end (D, M 32 with h13, M 48 after 13, 15, 17, each change), folders
`C_tail/D<value>`. Time per harmonic and size of h15, h17 forecast in `out-1326u/forecast.md` section 6: score it.
Cap: 14 h from 13:20 UTC (03:20 on 12-24). At most 6 threads, below-normal priority.

Disk: stop only below 5 GiB free on C: (t5 raised from 12). Delete nothing, touch nobody's files. Nathan's codecbench
session pauses busy processes at times (every thread Suspended, up to 20 min) and resumes them: resume nothing, do not
read a silent log as a hang, and leave paused time out of the minutes reported.

## State

- D 360 done and accepted: h13 at M 48 +9.96e-17, h15 -1.12e-13, h17 -8.37e-15, Delta 1.542701599615200906820159.
  h17 took two runs (README "Part C").
- D 360 moved start: first try (random noise on every sample) was my error, kept in `C_tail/D360_moved_noise/`.
  `move_start.py` now moves Delta alone by 1e-10 and `C.sh` passes `--settle 1`. t5: run it before anything counts.
- Running: hc t3z `i1326u-c3` = `C_tail/C_all.sh 519 300 360:move 747 896`; D 519 in h13 outer 1 at 17:30.

## Next

1. When `C_tail/run.log` says `done D519`: `hc kill t3z`, `mv C_tail/D300 C_tail/D300_aborted`, make `C.sh`'s release
   line call `$HERE/peak.py` (pause logger, tested) in place of `$HERE/../B_tail/peak.py`, then start
   `C_all.sh 360:move 300 747 896`:
   `MSYS_NO_PATHCONV=1 hc run --bg --name i1326u-c4 --outlive-parent -- 'C:\Program Files\Git\bin\bash.exe'
   C:/Users/nathan/Source/raw-1326u/I1326-surface/C_tail/C_all.sh 360:move 300 747 896`
2. Waits, one background shell each: `wait-arriba log <run.log> --pattern 'done D|STOP|all done' --timeout 6h` and
   `wait-arriba disk --available-below 5GiB --timeout 15h C:/` (running).
3. After each point: push its folder. A job writes into `raw-1326u`, so commit from the worktree
   `C:/Users/nathan/Worktrees/choptuik-large-d-raw/i1326-surface-push`: `git fetch`, `git checkout --detach
   origin/main`, copy the files in, commit, `git push origin HEAD:main`. Remove that worktree at the end.
4. At the end: table by `python cpoint.py table D360 D519 D300 D747 D896` (checks: `cpoint.py check DIR`, `same`,
   each with `--mutate=`), README "Part C", score the forecast, push, tell t5.

## Rules that still bind

Branch worktree `C:/Users/nathan/Source/choptuik-1326u` (wip/i1326-up, tip 4a3dc682, pushed; `hp/second_rates.py`
there is untracked on purpose): never push to main, no PR, post nothing on the issue. Venv
`C:/Users/nathan/Source/venv-i1326u`. Outputs `C:/Users/nathan/Source/out-1326u`. Do not touch the old clone
`choptuik-large-d-raw`. Commit titles at most 72 characters, body 1-3 sentences, no attribution. Every quoted number
from a file a script wrote; times from `date -u`; every new check has a mutation. Stop only programs you started.
