# I1153-macm3/m384b: M 384 at D 3.021 (from dh170's call-1 state) and D 3.020 (#1153)

Machine: macm3 (MacBook Air M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
Order: t5's hc of 2026-12-09 (read 2026-12-09 23:21 UTC): (1) continue D 3.021 at M 384 from dh170's call-1 state (raw I1153-dh170/m384/, pushed about 00:30 UTC) to |F| < 1e-12; (2) then D 3.020 at M 384 from the parabola through 3.021 (this task), 3.022 (I1153-dh610/rn384) and 3.024 (I1153-macm3/rn), to |F| < 1e-20.
Code: the worktree ~/Source/choptuik-i1153m3b (main cb6c9ab96; hp/i1153/pilot.py and march_rn.py are identical to branch wip/i1153-renode a449041d, `git diff --stat` empty for both files), venv ~/Source/venv-macm3-i1153b, hp built 2026-12-08 19:45 UTC (I1153-macm3/rn/build.log). THREADS 4 until D 4.25's lift ends (I1231-macm3b, run 4), then 6, nice 10.
Stop rules (t5): a call cutting |F| by less than 10x ends that D; the pilot's own rules; margin below 2.8e-4; cap 14 h from the first call. On a failed D nothing else runs.
- `desk/`: predictions, written and pushed before each D's first call.
