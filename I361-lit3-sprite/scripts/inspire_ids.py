#!/usr/bin/env python3
"""inspire_ids.py arxivid...: INSPIRE title, authors, journal reference of each arXiv id."""
import sys, json, urllib.request, urllib.parse
for i in sys.argv[1:]:
    u = "https://inspirehep.net/api/literature?" + urllib.parse.urlencode({"q": "arxiv:" + i, "fields": "titles,authors.full_name,publication_info,dois"})
    h = json.load(urllib.request.urlopen(u, timeout=40))["hits"]["hits"]
    if not h: print(i, "NOT FOUND"); continue
    m = h[0]["metadata"]; pi = m.get("publication_info", [{}])[0]
    print(i, "|", m["titles"][0]["title"][:90], "|", "; ".join(a["full_name"] for a in m["authors"][:5]), "|", pi.get("journal_title"), pi.get("journal_volume"), pi.get("page_start") or pi.get("artid"), pi.get("year"))
