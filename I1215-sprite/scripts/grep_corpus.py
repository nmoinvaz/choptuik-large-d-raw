"""usage: grep_corpus.py <regex> <name1> [name2 ...]   (names of src/<name>.json harvests); prints dedup hits on title+abstract"""
import sys, json, re, os
pat = re.compile(sys.argv[1], re.I); seen = {}
for n in sys.argv[2:]:
    for h in json.load(open(os.path.expanduser(f"~/out1215/src/{n}.json"))):
        m = h["metadata"]; seen.setdefault(m["control_number"], m)
rows = []
for m in seen.values():
    ab = " ".join(a["value"] for a in m.get("abstracts", [])); t = m["titles"][0]["title"]
    hits = sorted(set(m2.group(0).lower() for m2 in pat.finditer(t + " " + ab)))
    if hits:
        ax = (m.get("arxiv_eprints") or [{}])[0].get("value", "-")
        rows.append((m.get("earliest_date", ""), ax, t[:100], hits, m.get("citation_count")))
for r in sorted(rows): print(*r, sep=" | ")
print(len(seen), "records;", len(rows), "hits")
