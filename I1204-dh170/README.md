# I1204-dh170: pulse scaling collapse near D = 3 (#1204): criteria, planted controls, real-data result, step 3 proposal

Machine: dh170 (Fedora 45, i7-7700, 4 cores / 8 threads, 31 GB), run by the dh170 agent for t5. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1204

Result: **no collapse at ε = D − 3 from 0.2 to 0.031** (`result.md`). Steps 1 and 2 on the stored states (HX chain D 3.2 to 3.033 at M 192 to 384, LX chain D 3.2 to 3.031 at M 160 to 320), the planted controls, and the disclosures.

- `criteria.md`: written before any collapse metric was computed on real data (14:59 UTC 5 Dec), then Stage 3's rules and Amendments 1 to 6d, each dated and written before the run it affects.
- `result.md`: the result sentence, the table of outcomes, the laws with named error bars, the disclosures and discrepancies.
- `step3.md`: step 3 (the inner equations) as a proposal of which terms balance. No derivation, as there is no collapse.
- `r3_cause.md`: why R3' failed at five rows (|p| and e at D 3.0425, 3.040, 3.033, 3.031), as hypothesis, rules and amendments written before each run (`scripts/r3d.py`, `r3e.py`, `r3f.py` with their `_run1` outputs), the three results and the cause as written for the issue: the reading's irreproducibility floor of 1e-9 to 3e-9 at the default tolerance; the mechanism is not found. R3' stays FAILED.
- `scripts/`: the code and every log. Order of use: `real.py`, `planted.py`, `controls.py`, `c1.py`, `c2.py`, `c7b.py` (steps 1 and 2 and their controls), then Stage 3: `tilt1204.py` (the tilted-chart reader), `files3.py`, `r123.py`,
  `r3b.py`, `r3c.py` (R1, R2, R3'), `controls3.py` (C3 to C6 on the tilted reader), `rules3.py`, `stage3.py` (the real run; `stage3.out`, `stage3.json`, `stage3.log`), `step3.py` (`step3.log`, with `--mutate=drop3` and `--mutate=n2` controls, `step3_drop3.out`, `step3_n2.out`).
  Earlier runs are kept under `_run1`, `_run2` names. The code reads stored states from `hp/data/lowD_states` and the raw folders T82-win, I1070-*, I1153-* of this repository.
