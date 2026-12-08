# I1220-win2: a full solve below D 216 started from the stored chain state at its own D, up to the jump and the ks gate

Machine win2 (20 cores), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1220. Beside #1177's walk, 4 threads, under 30 min.
Criteria: criteria.md (written and pushed before any run). The code is hp at d40a9c62 + ks_gate 3b3bfc60 (D:\choptuik-i1177), the tools of
I1177-win2/below216 (form_s.py jump as ladder_new.sh calls it, with `--states` (form A, the chain's layout) in place of `--states_s`).
