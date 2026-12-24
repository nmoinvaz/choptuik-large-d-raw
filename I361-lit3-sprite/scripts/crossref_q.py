#!/usr/bin/env python3
"""crossref_q.py doi...: authors, title, container, volume, issue, page, issued of Crossref records."""
import sys, json, urllib.request
for d in sys.argv[1:]:
    try:
        m = json.load(urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/" + d, headers={"User-Agent": "lit-check (mailto:none@example.org)"}), timeout=30))["message"]
        au = "; ".join((a.get("given", "") + " " + a.get("family", a.get("name", ""))).strip() for a in m.get("author", []))
        print(d, "|", au, "|", " ".join(m["title"][0].split())[:120], "|", (m.get("container-title") or [""])[0], m.get("volume"), m.get("issue"), m.get("page"), m.get("issued", {}).get("date-parts"))
    except Exception as e:
        print(d, "ERR", e)
