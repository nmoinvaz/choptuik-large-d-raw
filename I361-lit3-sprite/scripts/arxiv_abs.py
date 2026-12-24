#!/usr/bin/env python3
"""arxiv_abs.py id...: title, authors, journal_ref, comments and abstract of arXiv ids (export API)."""
import sys, urllib.request, textwrap, xml.etree.ElementTree as ET
ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
r = ET.fromstring(urllib.request.urlopen("https://export.arxiv.org/api/query?max_results=50&id_list=" + ",".join(sys.argv[1:]), timeout=40).read())
for e in r.findall("a:entry", ns):
    g = lambda t: (e.find(t, ns).text or "").strip() if e.find(t, ns) is not None else ""
    print("==", g("a:id").split("/abs/")[-1], g("a:published")[:10], "|", " ".join(g("a:title").split()))
    print("  authors:", ", ".join(a.find("a:name", ns).text for a in e.findall("a:author", ns)))
    print("  journal:", g("x:journal_ref"), "| doi:", g("x:doi"), "| comment:", g("x:comment")[:100])
    print(textwrap.indent(textwrap.fill(" ".join(g("a:summary").split()), 150), "  "))
