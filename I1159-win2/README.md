# I1159-win2: the #1159 platform audit's Windows side (FLINT probes and the stand-in audit)

Machine: win2 (desktop-pc, Windows 11, Intel Core Ultra 7 265K), Git Bash, python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4
(`C:\Users\nathan\Source\venv-i1078`; `versions.txt`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1159

From `solver/proof/` of a fresh clone at 1e609188 (branch wip/1159-detla), 2026-12-03, run by t5 over hc:
`PY=<venv>/Scripts/python.exe bash probes_1159.sh <out> win2` (flint_probe.py plain, --wide, --all, --exact; all exit 0)
and `STANDIN=numpy.linalg.qr,numpy.argsort,numpy.linalg.eig,math.acos bash audit_1159.sh <out> WS` (08:37–08:42 UTC, run in its own terminal on win2 after hc exec's 60 s limit cut the first attempt; box, krawczyk and row 11 exit 0).
The Mac's files are in I1159-mac, dh370's in I1159-dh370.

## Step 3 run (2026-12-03 09:21–09:27 UTC, commit 8656b9ab)

WF (`bash audit_1159.sh <raw>/I1159-win2 WF`, la=flint default) in its own terminal on win2; box, krawczyk and row 11 exit 0.

## Row rerun and the review fixes (2026-12-03)

WF row rerun at 8656b9ab (`STEPS=row`, 09:4x UTC, exit 0) with its run folder `WF_runs/` (row_11.json), which the first copy lost. At 3f185696: `probe_tiny_win2.txt` (exit 0) and `design_hash_win2.txt` (758d0deb283947a8).

WF3 at 3f185696 (flint, STEPS=row, after the review fixes): row 11 exit 0 (to 10:30 UTC), with WF3_runs/.

## Step 5 (2026-12-03, F = 46a332ed)

`step5/`: stage 1, 11:04–11:11 UTC, 38 of 39 steps as expected; each stage folder has its own README and exits.tsv.

Step 5 at runner 392f67d2 (F 46a332ed): stage 1 rerun 39 of 39; stage 2 51 of 51 steps as expected (to 11:53 UTC).

Step 5 at F2 42579187 (step5-F2/): stage 1 39 of 39 (12:10 UTC), stage 2 51 of 51 (12:40 UTC); stage 3 running, its files here are partial until its end push.
Stage 3 at F2: 28 of 56 steps as expected (13:58 UTC): jump_M5 exit 2 and cover_M5_row17 exit 1, the same two steps as on mm5; see #1159.

## probes/ (#1159 review F3, at ce1f499f)

`detla.py --selftest` (selftest_win2.txt, SELFTEST PASS, 37 ok) and `flint_probe.py --matmul` (probe_matmul_win2.txt), run from solver/proof of a worktree at ce1f499f, python-flint 0.9.0, FLINT 3.6.0, 2026-12-03 ~15:30 UTC. Windows output with CR removed.
`flint_probe.py --matmul` at d59cdc77 (110 lines with the graded cases and the in-order control): probe_matmul110_win2.txt.
