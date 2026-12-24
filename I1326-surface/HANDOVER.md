# Handover, #1326 on the Surface laptop (written 2026-12-23 written state below)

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

## State: closed

D 360, 519 and 300 done at M 48, control passed. D 747 not finished (h13, h15 not released: inner stalls at 5e-25), D 896
not run. No process of this task is running. README "Part C" has the table and D 747's command; the branch
`wip/i1326-up` has `REPORT_1326u.md`.
