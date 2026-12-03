# I1159-mm5: #1159 step 5 on arm64 (macmini-m5-pro), the regenerated certificate outputs per stage

Machine: macmini-m5-pro (Apple M5 Pro, arm64, macOS), Python 3.14 (`~/venv-314`), python-flint 0.9.0, FLINT 3.6.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1159. Run by t5 over hc, from `solver/proof/` of a checkout at
F = 46a332ed (wip/1159-detla), with `step5_run.py <stage> --jobs=4`; each stage's folder has its own README and
`exits.tsv`. Stage 1: 2026-12-03 11:04–11:10 UTC, 38 of 39 steps as expected.
Stage 1 rerun at runner 392f67d2: 39 of 39 (11:23 UTC). Stage 2: 51 of 51 steps as expected, 11:23–11:47 UTC.

Step 5 at F2 42579187 (step5-F2/): stage 1 39 of 39 (12:09 UTC), stage 2 51 of 51 (12:33 UTC); stage 3 running, its files here are partial until its end push.
Stage 3 at F2: 28 of 56 steps as expected (13:31 UTC): jump_M5 exit 2 (lemma 6a(5) NOT established, step size underflow) and cover_M5_row17 exit 1 (detla.perron_mid no convergence); see #1159.

## probes/ (#1159 review F3, at ce1f499f)

`detla.py --selftest` (selftest_mm5.txt, SELFTEST PASS, 37 ok) and `flint_probe.py --matmul` (probe_matmul_mm5.txt), run from solver/proof of a worktree at ce1f499f, python-flint 0.9.0, FLINT 3.6.0, 2026-12-03 ~15:30 UTC. Windows output with CR removed.
`flint_probe.py --matmul` at d59cdc77 (110 lines with the graded cases and the in-order control): probe_matmul110_mm5.txt.
