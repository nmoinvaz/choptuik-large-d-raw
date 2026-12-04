import sys
rows = [l.rstrip("\n").split("\t") for l in open("classify.err") if l.strip()]
hdr, body = rows[0], rows[1:]
names = {"b3": "`b3_*`", "b5": "`b5_*`", "b7": "`b7_*`, `validated_int_*`", "b8m": "`b8m_*`", "capd_check/": "`capd_check/` (external code)",
         "data/": "`data/`", "lemma6*": "`lemma6_*`", "lemma6b1_runs/": "`lemma6b1_runs/`", "lemma6b1_runs_M3/": "`lemma6b1_runs_M3/`",
         "lemma6b1_runs_M3_cert/": "`lemma6b1_runs_M3_cert/`", "lemmas_M_runs/": "`lemmas_M_runs/`", "logs/": "`logs/`",
         "other": "other top level", "review_*": "`review_*/` (records)", "trunc": "`trunc_*`", "total": "**total**"}
print("| family | files | in step5_inventory | equal | differs, 1e-6 or less | differs, more | not reproducible | skipped | inventory (F3 only) | listed |")
print("|---|---|---|---|---|---|---|---|---|---|")
for r in body:
    n = names.get(r[0], r[0])
    v = r[1:10]
    if r[0] == "total":
        v = [f"**{x}**" for x in v]
    print("| " + n + " | " + " | ".join(v) + " |")
