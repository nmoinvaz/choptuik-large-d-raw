# Handover, #1326 on the Surface laptop (written 2026-12-23 20:40 UTC)

Session `choptuik-surface-i1326-me2` (hc t3p), coordinator `nathans-macbook-air-m5-3/t5`, report by `hc send` to it.
Jobs done: D = 2,000 (accepted), part A rates (accepted), part B harmonics at D 2,000 (accepted). Now: part C.

## Part C (t5's brief)

At D 360, 519, 300, 747, 896: win2's h13 state at M 32 resampled to M 48, release 13, 15, 17 (19 only if h17 moves
Delta by more than 1e-14). Stop and tell t5 if h17 moves Delta by more than h15 at any D, or a residual ends above
1e-30. Controls: how much 48 samples alone change Delta, and the first point again from a start moved by 1e-10, which
must return to the same Delta. One table at the end (D, M 32 with h13, M 48 after 13, 15, 17, each change), folders
`C_tail/D<value>`. Time per harmonic and size of h15, h17 forecast in `out-1326u/forecast.md` section 6: score it.
Cap: 14 h from 13:20 UTC (03:20 on 12-24). At most 6 threads, below-normal priority.

Disk: stop below 2 GiB free on C: (t5, 20:06). Delete nothing, touch nobody's files. Nathan's codecbench
session pauses busy processes at times (every thread Suspended, up to 20 min) and resumes them: resume nothing, do not
read a silent log as a hang, and leave paused time out of the minutes reported.

## State

- D 360, D 519 done, control passed (h13 only, 9.8e-28), all pushed (raw 0f2e4f88) with the table and the commands.
- D 300 stopped at the 2 GiB limit 20:28 (`C_tail/D300_disk/`, h13 outer 0 accepted). D 896 dropped by t5.
- No solver of mine is running. t5: post nothing more for now.

## Next (t5, about 20:30)

1. A background `wait-arriba disk --available-above 6GiB --for 60s` runs until 00:30 UTC on 12-24.
2. If it fires: `MSYS_NO_PATHCONV=1 hc run --bg --name i1326u-c10 --outlive-parent --
   'C:\Program Files\Git\bin\bash.exe' C:/Users/nathan/Source/raw-1326u/I1326-surface/C_tail/C_all.sh 300:step 747`,
   with background waits on `C_tail/run.log` ('done D|STOP|all done') and on `--available-below 2GiB`.
3. If it has not fired by 00:30 UTC: send t5 one line and stop for good (t5 runs D 300 and 747 on win2).
4. After a run: push from `C:/Users/nathan/Worktrees/choptuik-large-d-raw/i1326-surface-push` (README is current only
   there), add the rows by `cpoint.py table`, score, report, remove that worktree.

## Rules that still bind

Branch worktree `C:/Users/nathan/Source/choptuik-1326u` (wip/i1326-up, tip 4a3dc682, pushed; `hp/second_rates.py`
there is untracked on purpose): never push to main, no PR, post nothing on the issue. Venv
`C:/Users/nathan/Source/venv-i1326u`. Outputs `C:/Users/nathan/Source/out-1326u`. Do not touch the old clone
`choptuik-large-d-raw`. Commit titles at most 72 characters, body 1-3 sentences, no attribution. Every quoted number
from a file a script wrote; times from `date -u`; every new check has a mutation. Stop only programs you started.
