"""INSPIRE query -> ledger.tsv row + printed hits. usage: inspire_search.py "<query>" [size]"""
import sys, json, urllib.parse, urllib.request, datetime, os
q = sys.argv[1]; size = int(sys.argv[2]) if len(sys.argv) > 2 else 25
url = ("https://inspirehep.net/api/literature?q=" + urllib.parse.quote(q) +
       f"&size={size}&sort=mostrecent&fields=titles,authors.full_name,arxiv_eprints,dois,publication_info,control_number,citation_count,earliest_date")
r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lit-review-1215"}), timeout=30))
tot = r["hits"]["total"]
led = os.path.expanduser("~/out1215/ledger.tsv")
with open(led, "a") as f:
    f.write("\t".join([datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M"), "INSPIRE", q, str(tot)]) + "\n")
print(f"# {q}  -> total {tot}")
for h in r["hits"]["hits"]:
    m = h["metadata"]
    ax = (m.get("arxiv_eprints") or [{}])[0].get("value", "-")
    au = ", ".join(a["full_name"] for a in m.get("authors", [])[:3])
    pi = m.get("publication_info", [{}])[0]
    j = f'{pi.get("journal_title","")} {pi.get("journal_volume","")} ({pi.get("year","")}) {pi.get("artid","")}'.strip()
    print(f'{h["id"]}\t{ax}\t{m.get("earliest_date","")}\tc={m.get("citation_count")}\t{m["titles"][0]["title"][:100]}\t{au}\t{j}')
