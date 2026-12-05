#!/usr/bin/env python3
"""C1 comparison: compare_c1.py OUT JSON REF_OUT REF_JSON -> prints each rule and PASS/FAIL, exit 1 on FAIL (rules in REPORT.md)."""
import json
import re
import sys

out, js, ref_out, ref_js = sys.argv[1:5]
strip = lambda s: re.sub(r"; written .*$|written \S+$", "", s)  # noqa: E731
a, b = [strip(l.rstrip("\n")) for l in open(out)], [strip(l.rstrip("\n")) for l in open(ref_out)]
ok_i = a == b
for x, y in zip(a, b):
    if x != y:
        print("  line differs:\n    got", x, "\n    ref", y)
if len(a) != len(b):
    print("  line count", len(a), len(b))
J, Rj = json.load(open(js)), json.load(open(ref_js))
ok_ii = all(J[k] == Rj[k] for k in ("Delta_inf", "Delta_3", "rows", "rows_by_group", "K", "n_s_exact")) and J["c"] == Rj["c"]
nbad = sum(1 for x, y in zip(J["c"], Rj["c"]) if x != y)
rel = lambda x, y: abs(x - y) / abs(y)  # noqa: E731
ok_iii = rel(J["max_abs_residual_over_sigma"], Rj["max_abs_residual_over_sigma"]) <= 1e-12 and rel(J["chi2_per_dof"], Rj["chi2_per_dof"]) <= 1e-12
print(f"(i) printed lines equal: {ok_i}")
print(f"(ii) Delta_inf {J['Delta_inf']} vs {Rj['Delta_inf']}, Delta_3, rows, groups, K and all {len(Rj['c'])} c equal: {ok_ii} ({nbad} c strings differ)")
print(f"(iii) max|r|/sigma {J['max_abs_residual_over_sigma']!r} vs {Rj['max_abs_residual_over_sigma']!r}, chi2/dof {J['chi2_per_dof']!r} vs {Rj['chi2_per_dof']!r} to 1e-12: {ok_iii}")
verdict = "PASS" if (ok_i and ok_ii and ok_iii) else "FAIL"
print("VERDICT", verdict)
sys.exit(0 if verdict == "PASS" else 1)
