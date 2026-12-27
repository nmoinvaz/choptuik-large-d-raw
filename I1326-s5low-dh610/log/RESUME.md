# RESUME #1326 s5log (dh610-fedora)

Task: solution 5 below D 9.5 with log_colloc.py (branch wip/i1326-s5-log from f1d087a73, worktree ~/Source/choptuik-1326log).
Stop at D 7, at the memory limit (ulimit -v 20000000), at two failed starts with a known cause, or at 05:00 UTC.

Run: `cd ~/Source/out-1326s5low/log; T=7200 ./logrun.sh LOGFILE <log_colloc.py args>` (3 threads, nice 8, ulimit -v 20 GB; T is the timeout in s, default 2400).
Paths are relative to the log folder: states and jsonl in st/, logs in *.log.

Done
- D 10 (series state M 57 J 2800 -> new solver): M 57 N 112 5.2630232294 (start off -8.1e-8, 2.0 GB, 533 s); M 65 N 112 5.2630231903 (-3.9e-8 from M 57, 2.5 GB, 887 s); M 65 N 124 5.2630232583 (+6.8e-8, 2.9 GB, 1006 s). Series row 5.263023135955: 1.2e-7 below.
- D 9.5: walk running, `T=7200 ./logrun.sh walk_9.5.log walk st/s5 9.5 st/s5_D10_m65_D10_M65_N124_1.3_0.0276_n1.npz 57 112 --uend=1.3 --aim=1e-7 --show`

Next: compare D 9.5 with the held series row (5.575708169269) after both steps; then
`T=7200 ./logrun.sh walk_9.log walk st/s5 9,8.5,8,7.6,7.2,7 <D 10 npz>,<D 9.5 npz> M N --uend=1.3 --aim=1e-7 --show` (use the last point's M and N).
Table: `python log_colloc.py rows OUT.csv 5:dh610:st/s5_points.jsonl` (from the worktree's solver/inner_conv, to hp/data/points_log_s5.csv).
Push: states and logs with the raw push (folder log/ in I1326-s5low-dh610), code branch with git push -f origin HEAD:refs/heads/wip/i1326-s5-log. Never push to main.
Kill a run: process-arriba kill --full 'log_colloc.py walk'.

t5 rule (from 00:00 UTC 27 Dec): every solve below 10 GB (1.4 * 8 * (2 (M+1)(N+1))^2 bytes, so 2(M+1)(N+1) <= 29800) and one solve at a time, until t5 says otherwise. A point that needs more waits for the piecewise version.

00:35 UTC 27 Dec: t5 handed out log_chain.py (head of wip/i1326-lowd-math, worktree ~/Source/choptuik-1326log now at 8f52d01e0, branch wip/i1326-s5-log):
python3 solver/inner_conv/log_chain.py walk st/p5 9.5,9,8.5,8,7.5,7 STATE.npz,... --fine --fill=1.2 (six nearest states; below 12 GB, 6 threads, one solve at a time, free -g >= 14 GB before each solve).
Solve D 9.5 first and stop to compare with the series 5.575708169269 (report the difference); layout step judges the fill (below 1e-6, else --fill=1.4). Cap 05:00 UTC.
New-solver npz states in log/st: D 11 and 10.5 (M 57 N 112), D 10 (M 57 N 112, M 65 N 112/124), D 9.5 (M 57 N 112; M 65 N 112/124 running).
00:56 UTC: worktree now b4f992ff6 (only log_chain.py differs from 8f52d01e0; log_colloc.py same). Rows made with old solver (log_colloc at 8f52d01e0/f1d087a73 solve): D 10, 10.5, 11, 11.5, 12, 9.5 npz states in log/st.
01:36 UTC: worktree on 46fa5227e (t5). D 9.5 and D 9 rows made on b4f992ff6 (--harm=13); D 8.5 onward on 46fa5227e.
02:32 UTC: D 7 on 46fa5227e with PYTHONPATH md-107a-site (multidouble 10.6.0), chainrun2.sh; D 7.5 done on stock multidouble 7.2.0 (factors 31.8 s, 6 passes 266 s at M 109)
03:40 UTC: D 7 done (M 125, steps -2.7e-8, -2.8e-8). REPORT.md written, raw push next. Stop condition D 7 reached.
(clock at that line: 03:26 UTC)
2026-12-27 05:15 UTC D 6.6 row committed 542f82f1d; walk6b waits for 31 GiB available, then 6.25 and 5.95
slip: used sleep 2 in a Bash call at the stop watcher; no loop
2026-12-27 11:26 UTC D 6.25 walk6 killed by my own 6 h timeout (exit 124) at M 165 N 339, M step -1.2e-6, layout step +5.5e-5; tries used 2 of 6; restart walk6c.sh D 6.25 with --tries=4 --fill=1.3 from the D 6.25 M165 state
2026-12-27 13:14 UTC D 6.25 counts by steps (M 181 N 394), process peak 18.1 GB above the 16 cap; committed 18788fb09; D 5.95 not started (t5); raw push, final report next
