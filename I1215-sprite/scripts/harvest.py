"""Harvest INSPIRE records (title, abstract, ids) for a query into src/<name>.json, and log to ledger.tsv.
usage: harvest.py <name> "<query>" [maxrecords]"""
import sys, json, urllib.parse, urllib.request, datetime, os, time
name, q = sys.argv[1], sys.argv[2]; mx = int(sys.argv[3]) if len(sys.argv) > 3 else 500
fields = "titles,authors.full_name,arxiv_eprints,dois,publication_info,control_number,citation_count,earliest_date,abstracts,keywords"
out, page, tot = [], 1, None
while True:
    url = ("https://inspirehep.net/api/literature?q=" + urllib.parse.quote(q) +
           f"&size=100&page={page}&sort=mostrecent&fields={fields}")
    r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lit-review-1215"}), timeout=60))
    tot = r["hits"]["total"]; hs = r["hits"]["hits"]
    out += hs
    if not hs or len(out) >= min(tot, mx): break
    page += 1; time.sleep(1)
json.dump(out, open(os.path.expanduser(f"~/out1215/src/{name}.json"), "w"))
with open(os.path.expanduser("~/out1215/ledger.tsv"), "a") as f:
    f.write("\t".join([datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M"), "INSPIRE", q, f"total {tot}; harvested {len(out)} -> src/{name}.json"]) + "\n")
print(name, "total", tot, "harvested", len(out))
