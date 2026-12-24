#!/usr/bin/env python3
"""inspire_q.py 'query' [n]: first n INSPIRE literature hits (arxiv id, year, title, first authors)."""
import sys, json, urllib.request, urllib.parse
q = sys.argv[1]; n = sys.argv[2] if len(sys.argv) > 2 else "10"
u = "https://inspirehep.net/api/literature?" + urllib.parse.urlencode({"q": q, "size": n, "fields": "arxiv_eprints,titles,authors.full_name,publication_info,earliest_date", "sort": "mostrecent"})
d = json.load(urllib.request.urlopen(u, timeout=40))
print("total", d["hits"]["total"])
for h in d["hits"]["hits"]:
    m = h["metadata"]; a = m.get("arxiv_eprints", [{}])[0].get("value", "-"); au = ", ".join(x["full_name"] for x in m.get("authors", [])[:3])
    print(a, "|", m.get("earliest_date", "")[:4], "|", m["titles"][0]["title"][:100], "|", au)
