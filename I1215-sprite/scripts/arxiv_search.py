"""arXiv API query -> ledger.tsv row + printed hits. usage: arxiv_search.py '<search_query>' [max]"""
import sys, urllib.parse, urllib.request, datetime, os, re
import xml.etree.ElementTree as ET
q = sys.argv[1]; mx = int(sys.argv[2]) if len(sys.argv) > 2 else 15
url = "https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(q) + f"&max_results={mx}&sortBy=relevance"
x = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lit-review-1215"}), timeout=40).read()
ns = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}
r = ET.fromstring(x); tot = r.find("o:totalResults", ns).text
with open(os.path.expanduser("~/out1215/ledger.tsv"), "a") as f:
    f.write("\t".join([datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M"), "arXiv", q, tot]) + "\n")
print(f"# {q} -> total {tot}")
for e in r.findall("a:entry", ns):
    i = e.find("a:id", ns).text.split("/abs/")[-1]; t = re.sub(r"\s+", " ", e.find("a:title", ns).text)
    au = ", ".join(a.find("a:name", ns).text for a in e.findall("a:author", ns)[:3]); d = e.find("a:published", ns).text[:10]
    print(f"{i}\t{d}\t{t[:110]}\t{au}")
