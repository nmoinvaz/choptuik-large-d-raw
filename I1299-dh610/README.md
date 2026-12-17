# I1299-dh610: A/B of 2 MB pages (glibc.malloc.hugetlb=1) on form S's far-point residual

dh610 (i7-12700, Fedora 45, glibc 2.44, transparent huge pages `madvise`, defrag `madvise`).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1299. Run by t5 (coordinator) beside B384 (#1153).

- Code: hp scripts from main 55e8acb2 (worktree `~/Source/t5-1299`), kernel `~/Source/venv-1294` (main 55e8acb2).
- Scripts here: `ab_res.py` (one residual, its seconds and sha256; from I1098-mac-a/tools/ks_time.py), `ab.sh` (the
  A/B driver), `summary.py` (the table, the controls and the verdict by the issue's bars; planted selftest: a 5% gain
  reads WORTH PURSUING, equal times NO GAIN, differing bits or B without huge pages VOID with exit 1).
- States (not copied here):
  - C1: raw `I1098-dh170/ladder/D10000/tail_a/release_ls_h19_D10000.0000.npz` (7ef0d5d39; sha256 f5edf10ad7ce7531).
  - C2: raw `I1098-win2/ladder/D100000/tail_r2/release_ls_h17_D100000.0000.npz` (c8052861f; sha256 e59e60932cf9e6fb).
- Settings as D 100000's tail on win2: 5 threads, `HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
  OPENBLAS_NUM_THREADS=1`, the state's own kfreeze. Pinned to CPUs 0,2,4,6,8 (five P-cores), nice 10, 30-min cap a run.
- Arms: A without `GLIBC_TUNABLES`, B with `GLIBC_TUNABLES=glibc.malloc.hugetlb=1`.
- Order: A B B A (and repeats), one process per run. The C2 ks is set from the pilot so that a residual takes minutes.

Bars and forecast are in the issue, written before any run. Files: `<tag>_<n><arm>.log` (the run with
`/usr/bin/time -v`), `<tag>_<n><arm>.mem` (Rss and AnonHugePages every 2 s), `<tag>_order.log` (start, end and load).

## Pilot (pilot2, 18:44-18:53 UTC; not scored)

C1 at ks 10600, order AB. Both controls pass: the same sha256 (5b57580289e67ca0), B 93% of its RSS in huge pages, A 0%.
A took 326.6 s (207% CPU) while W44's factor still ran beside B384; B took 201.0 s (300% CPU) after the factor ended.
So the wall times are confounded by load, and the pilot is not scored. User CPU: A 681.6 s, B 605.9 s (-11.1%).
Minor faults: A 757,749, B 147,743 (5.1 times fewer; the forecast of at least 10 times missed). System time: 0.74% and
0.83% of user time (forecast under 2% in A: hit). `void/` holds the first pilot, stopped because its sampler read the
wrong process.

## Scored run C1 (registered before it starts)

C1 at ks 10600, order ABBAABBA (four pairs), started by unit `t5-1299-c1` once W44's rii.py (pid 3172458) exits,
so that only B384 (10 threads) runs beside it. Scored by `summary.py OUT c1` on the residual's wall time. User CPU
is reported as well but not scored. C2 follows on D 100000's state, at a ks set from C1's times.

## C1 result (19:22-19:34 UTC): NO GAIN by the registered bar

`summary.py OUT c1` (c1_summary.txt): both controls pass (same sha256 5b57580289e67ca0 in all eight runs; B 87-90% of
RSS in huge pages, A 0%). Pairs (B - A)/A in residual time: -8.19%, +1.77%, +1.50%, +8.35%; median d +1.63% (bar for
no gain: d > -1%). The A spread s is 126% because the load fell during the test (13 to 5, as B384's call 5 went into
its line search and ended at 19:32:52): the first pair ran about 2.5 times slower than the rest, and the last pair's B
ran partly beside B384 while its A ran alone. User CPU by pair: -7.7%, -5.5%, -0.2%, +12.9%. Minor faults: B 136k-152k
against A 764k-775k (5.3 times fewer). System time: A 0.75-1.18% of user time, B 0.50-0.80%.

Forecast scored: d from -3% to +1%: missed (+1.63%, just above). System time under 2% of user time in A: hit.
At least 10 times fewer minor faults in B: missed (5.3 times).

## Scored run C2 (registered before it starts)

D 100000's h17 state at ks 10600 (its 12,886 steps, 9.4 times C1's), order ABBA, unit `t5-1299-c2`, the same bars.
dh610 is otherwise idle apart from t2t's short line check of B384 (#1153, at most 10 threads, not on CPUs 0,2,4,6,8).

## C2 result (19:35-19:45 UTC): NO GAIN by the registered bar

`summary.py OUT c2` (c2_summary.txt): both controls pass (same sha256 be6dffa579526702 in all four runs; B 97% of RSS
in huge pages, A 0%). dh610 was quiet (load 1-5, about 4 of 5 threads busy in every run). Residual times: A 135.78 s
and 135.32 s (spread 0.34%), B 147.58 s and 135.98 s. Pairs (B - A)/A: +8.69%, +0.49%; median d +4.59% (no gain:
d > -1%). Minor faults: B 30,901-32,325 against A 537,453-538,579 (17 times fewer). System time: A 0.12% of user time,
B 0.03%.

Forecast scored: d from -5% to +1%: missed (+4.59%). System time under 2% of user time in A: hit. At least 10 times
fewer minor faults in B: hit (17 times).

## Answer

2 MB pages do not make form S's far-point residual faster: no gain on D 10000's state (C1, d +1.6%) or on D 100000's
(C2, d +4.6%), with the same bits. Page faults cost little here: the kernel's share of the CPU time is 0.1-1.2% of
user time with 4 kB pages, so removing 80-94% of the faults saves almost nothing, and the arithmetic is not limited by
the TLB. In C2 the first B run was 8.7% slower than its A and the second equal to its A; the first may include the
kernel's compaction of free memory into huge pages, which was not examined.
