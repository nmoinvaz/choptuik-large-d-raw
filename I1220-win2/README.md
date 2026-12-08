# I1220-win2: a full solve below D 216 started from the stored chain state at its own D, up to the jump and the ks gate

Machine win2 (20 cores), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1220. Beside #1177's walk, 4 threads, under 30 min.
Criteria: criteria.md (written and pushed before any run). The code is hp at d40a9c62 + ks_gate 3b3bfc60 (D:\choptuik-i1177), the tools of
I1177-win2/below216 (form_s.py jump as ladder_new.sh calls it, with `--states` (form A, the chain's layout) in place of `--states_s`).

## 8 Dec 2026 20:09 UTC: err_xcheck_M is the first full step, not a measured shift

`err_xcheck_M` of the records in I1177-win2/below216_records is not a measured M 32 to 48 shift. All 125 carry the basis text below; X3 and xcheck_M.csv cover the 121 of them that the #1220 loop graded (not D 179.5, 187.5, 196.0 and 206.0).

The record's basis text says the h13 re-converge at M 48 "moved Delta by this, the M 32 to 48 shift at kfree 13 as measured". The files say otherwise:

* The term is the absolute first full Newton step's `dDelta_full` of the M 48 h13 re-converge (tail/release_ls.jsonl, harm 13, outer 0): an upper estimate. grade_t3b's X3 reads it back for the 127 D of the #1220 loop (121 have a folder here) and it equals the record's value to 4.2e-5 relative at most (the record keeps 5 digits).
* The saved h13 states differ by less: |Delta(M 48 h13) - Delta(M 32 h13)| (tail/ and rls13/ states) is 1.1e-7 to 0.080 of that step (median 5.4e-5). Per D: I1220-win2/grade_t3b/xcheck_M.csv (first step, term, err_sum, saved-state shift, ratio).
* err_xcheck_M / err_sum is 0.862 (D 85) to 1.000 and 0.997 or more at 111 of 127 D: err_sum is mostly this first step, not a measured shift.

The pushed records keep their values and the Delta tables stay on them. The term is conservative: the saved-state shift is smaller. Its definition and value are unchanged; replacing it by the saved-state shift is a separate decision with its own registered check. make_records_win2.sh states the basis correctly for records made from now on.
