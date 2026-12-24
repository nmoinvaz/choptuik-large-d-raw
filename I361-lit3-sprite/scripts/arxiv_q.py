#!/usr/bin/env python3
"""arxiv_q.py 'query' [n]: print id, date, title, authors of the first n arXiv API hits."""
import sys, urllib.request, urllib.parse, xml.etree.ElementTree as ET
q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
u = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": n, "sortBy": "relevance"})
ns = {"a": "http://www.w3.org/2005/Atom"}
r = ET.fromstring(urllib.request.urlopen(u, timeout=40).read())
for e in r.findall("a:entry", ns):
    i = e.find("a:id", ns).text.split("/abs/")[-1]; t = " ".join(e.find("a:title", ns).text.split())
    au = ", ".join(a.find("a:name", ns).text for a in e.findall("a:author", ns)[:4])
    print(i, e.find("a:published", ns).text[:10], "|", t[:110], "|", au)
