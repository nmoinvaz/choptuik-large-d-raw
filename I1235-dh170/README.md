# I1235-dh170: the pending step of D 20000 and D 32000 recomputed on the true residual

Machine: dh170 (Fedora 45, i7-7700, 4 cores / 8 threads, 31 GB), run by the dh170 agent for t5. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1235

- `criteria.md`: the pass rule, the control, the predictions, the stop rules and the memory guard, written before any run.
- `control/`: the judge's control at D 10000 (R-seqt's stored iterate must read 6.69e-3 again).
- `D20000/`, `D32000/`: the runs (a joint release of h15-h23 from the post-h15-step state with a new pc 23).
