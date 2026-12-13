# I1153-dh610/nh/polish: does one plain Newton call from a junk-converged state reach the table's floor

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 17:42 UTC, 13 Dec 2026).
Test: pilot.py without --junk, from junk B (D 3.0184, M 384, |F| 9.64e-17, Delta 2.18345774219604475), --tol 1e-26 --min_cut 2 --it_max 3,
8 threads, nice 10, beside the walk of ../cont384j (10 threads). If it reaches the floor, each junk point gets a plain polish and enters the Delta
table as an ordinary solve. Reason: in the 3.018 walk row the unremoved step fell from 499.6 to 0.0269 as |F| fell 1.08e-3 -> 1.3e-7, so the
near-null part of the step dies away near the solution; from |F| 1e-16 it should be about 1e-11.
Stop rule (t5): lam below 1 at call 1, or |F| above 1e-20 after call 1: stop and report. polish_guard.sh applies it to the first jsonl row
that has it 1 and stops the unit; its selftest feeds it rows that must and must not stop it.
Files: D3.0184/ (outputs), run_polish.sh, polish_guard.sh, desk_polish.md (forecasts and scoring).
