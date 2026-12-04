# I1098-win2/nkfloor: why the D 100000 tail's inner solve retried at the floor, what outer 1 will cost, and the fix (t5's order of 4 Dec 2026)

Machine: win2 (Windows 11, x86-64), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1098. Order (t5 hc, 4 Dec ~19:00 UTC): outer 0 of h13 cost 197364 s, 110212 s of it (56%) in inner it 2, a
rejected step turned into a central-difference retry (21 products, |F| 8.05e-40 -> 8.05e-40); answer from the code and from `tail/rls.log` and `nk.jsonl` (1) the inner loop's stop rules and which line sent the rejected step
to the central difference, (2) what the outer step needs (the gain from |F| to Delta; were inner its 1 and 2 needed), (3) whether outer 1 repeats the retry, with two predicted ends, (4) a fix as a diff with a planted
check that fails without it, on a branch without a PR. The running tail (root pid 20076, worker 29056, checkout `choptuik-nk` at 16166226) was only read.

- Code read: `hp/form_s_nk.py` and `hp/form_s.py` of 16166226 (the tail's commit, head of `wip/i1117-nk-fastmul7`); line numbers in the post are that commit's.
- Fix: branch `wip/i1098-nk-floor`, commit f62c2f0d (one commit on 16166226, no PR): `hp/form_s_nk.py` (NK.newton, `NK._raise_product`, `floor_stop`), `hp/form_s.py` (`--nk_floor_stop`),
  `hp/form_s_nk_floor_test.py`. `fix.diff` here is the same change.
- `tests/`: the planted check on the fixed code (`fixed.txt`, exit 0) and its controls (exit 1 each): `mutate_retry` (the rule off: four solves), `mutate_never` (no escalation at all: check b fails),
  `unfixed_file` (the unfixed form_s_nk.py of 16166226, in `variants/unfixed_16166226/`), `fixed_without_dz_guard` (the fix without its |dz| guard, `variants/`: check c fails). `exit_codes.txt` has every exit code.
  Run: `cd hp && python form_s_nk_floor_test.py [--mutate retry|never] [--nk_dir DIR]` (needs the multidouble package and mpmath; no kernel).
- `analysis/`: `esc_scan.py` and its output (every escalate event in the nk.jsonl files of the raw repository and what the retry returned: D 10000, 32000, 50000, 100000 and I1117-mm5's h5_ctl; the Mac copies of
  D 32000 and D 50000 repeat the same event), `gains.py` (dDelta per |F| at each inner step of outer 0), `predict_outer1.py` (the cost accounting of outer 0 and the predicted timeline of outer 1) and their outputs.

Slips: the first `--nk_dir` control pointed at a directory without a file named `form_s_nk.py`, so it ran the fixed file and exited 0; the first line of its output names the file in use, which I read, and the
variants now sit in directories of their own. One command made and removed an empty scratch directory in the live raw folder of I1098-win2 (`rmdir`, nothing else touched).
