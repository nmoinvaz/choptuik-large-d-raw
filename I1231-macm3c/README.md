# I1231-macm3c: which failed lifts have a series-tail floor (fail_tails.py over 29 stalled states and a planted control)

Machine: macbook-air-m3 (runner macm3, Apple M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231.
Order: t5, 2026-12-10 11:29 UTC. Code: main a4abee4bb, hp/i1231/fail_tails.py, venv-macm3-i1153b (hpkernel built from cb6c9ab9).
Inputs: the states of states_list.txt, read with git show from origin/main of this repository into ~/Source/raw-i1231c-in/ (same relative paths).
Expectation: desk.md (written before the runs). Output: fail_tails.jsonl, fail_tails.log, RESULT.md.
