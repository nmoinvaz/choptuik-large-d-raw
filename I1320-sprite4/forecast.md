# forecast (written 2026-12-22 02:30)
check_numbers.py --selftest: about 10 minutes. Expect it to pass every item and reject every shifted value, since no stored number
or checked file changed (the committed changes are D readers in scripts it does not import, and dd_parts, whose parts_exact
check it runs). Risk: it stops at hopf_law without hpkernel (not installed here); then hp/checks_partial.py is the fallback.

# forecast (written 2026-12-22 02:35), scoring of the first one below
selftest actual: 3201 of 3204 pass, 3204 of 3204 reject a shifted value, 12 min of the log's own clock? (started 02:30, ended by 02:34 on date).
 Forecast "all pass" was WRONG on two counts: (1) quadform_cut_compare: data/cut_compare.json leaves differ (2) float64_audit_fresh: parts_exact has 13 items, 5 rows.
Next: in ~/w1320-data (branch wip/i1320-dexact-data): regenerate cut_compare.json (made by the full run in out1320/qf/cut_new.json) and run
 float64_audit_table.py --items then --refresh. Forecast: ~5 min; the diff to data/float64_audit.csv adds 8 rows (parts_exact D1-D5, S3-S5) and no other
 row changes; check_numbers.py then passes in full on that branch.
# scored (check_numbers.py plain, on wip/i1320-dexact-data): forecast was 3204 of 3204 pass; actual 3204 of 3204, exit 0. The refresh also wanted to change
 unrelated rows (formula_table labels, gamma_points counts, dinf_quotes), left out: only the 8 parts_exact rows were added. 
