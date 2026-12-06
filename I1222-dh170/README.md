# I1222-dh170: a joint release of D 10000's harmonics 15-23 against the sequential record (#1222)

Machine: dh170 (Fedora 45, i7-7700, 4 cores / 8 threads, 31 GB), run by the dh170 agent for t5. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1222

- `criteria.md`: the pass rule, the control, the stop rules and the time predictions, written before any run.
- `check_1222.py`: the pass rule and the controls as a script, with `--mutate` controls that must fail.
- `result.md`: the verdict, the numbers and the limits. P1 and P2 pass; the controls C1, C2 and C3 fail.
- `check_1222.out`: `check_1222.py` on the real runs with every `--mutate` value.
- `rate_check.py`, `rate_check.out`: per-product jvp time of the sequential record against these runs, and the span
  with its products at C's rate.
- `A_joint/` (joint h15-h23), `C_left15/` (h15 alone), `C2_left15/` (a repeat of `C_left15`, bit-identical), each with
  `release_ls.jsonl`, `nk.jsonl`, `rls.log`, `wall.txt` and the saved state. The `*_pc.npz` preconditioners are not pushed.
- `A_result.md`: the readout of A at 22:20 UTC, before C (superseded by `result.md` where they differ: its per-product
  figure for the sequential h23 used the step time, 385 s, not the jvp time, 374 s).
- `smoke_d300/`: the D 300 checks of the new code path.
