# I1326-1326s3: the third echoing solution below D 14, form S and RT
Machine: win2 (desktop-pc)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: choptuik-large-d branch wip/i1326-s3-low. Started 2026-12-25 16:32 UTC.
runs/ holds form-S states (npz) and s3.jsonl records, rt/ the RT states and logs, logs/ the run logs.

The table is made from runs/ (rows: hp/data/points_1326s3.csv of the branch). logs/kscheck.jsonl has one line per state from
horizon_ks_check.py --kc2 (wip/i1328-fourth-low, 40f17e2f3); a state without a passing line gives no row. pilot/ holds
superseded solves (zero tails on 32 points, ties on c11/c9, mixed nodes): none of them is a row. states_for_rt/ has starts for the
RT form. scripts/ has the helpers, among them compare_series.py (output in logs/compare_series.log).
