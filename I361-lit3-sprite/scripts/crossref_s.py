#!/usr/bin/env python3
"""crossref_s.py 'bibliographic query' [n]: top Crossref hits (doi, authors, title, journal, volume, pages, year)."""
import sys, json, urllib.request, urllib.parse
q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
u = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": q, "rows": n, "select": "DOI,title,author,container-title,volume,issue,page,issued"})
for m in json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "lit-check"}), timeout=30))["message"]["items"]:
    au = "; ".join((a.get("given", "") + " " + a.get("family", "")).strip() for a in m.get("author", [])[:5])
    print(m["DOI"], "|", au, "|", " ".join(m["title"][0].split())[:100], "|", (m.get("container-title") or [""])[0], m.get("volume"), m.get("page"), m.get("issued", {}).get("date-parts", [[None]])[0][0])
