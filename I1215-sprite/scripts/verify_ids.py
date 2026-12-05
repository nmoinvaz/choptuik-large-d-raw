"""Compare claimed (arxiv id, first author surname, title fragment, year, journal fragment) with INSPIRE + arXiv records.
usage: verify_ids.py claims.tsv   |   verify_ids.py --selftest
claims.tsv columns: arxiv_id<TAB>surname<TAB>title_fragment<TAB>year<TAB>journal_fragment_or_-
Writes verified.tsv (one row per claim: PASS/FAIL, fields found)."""
import sys, json, re, urllib.parse, urllib.request, os, time
import xml.etree.ElementTree as ET
H = {"User-Agent": "lit-review-1215"}
def inspire(aid):
    u = "https://inspirehep.net/api/literature?q=" + urllib.parse.quote("arxiv:" + aid) + "&fields=titles,authors.full_name,arxiv_eprints,publication_info,dois,earliest_date,preprint_date"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=30))
    return r["hits"]["hits"][0]["metadata"] if r["hits"]["hits"] else None
def arxiv(aid):
    u = "https://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(aid)
    x = ET.fromstring(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=30).read())
    ns = {"a": "http://www.w3.org/2005/Atom", "r": "http://arxiv.org/schemas/atom"}
    e = x.find("a:entry", ns)
    if e is None or e.find("a:title", ns) is None or "Error" in (e.find("a:title", ns).text or ""): return None
    return dict(title=re.sub(r"\s+", " ", e.find("a:title", ns).text), authors=[a.find("a:name", ns).text for a in e.findall("a:author", ns)],
                date=e.find("a:published", ns).text[:10], jref=(e.find("r:journal_ref", ns).text if e.find("r:journal_ref", ns) is not None else "-"))
def norm(s): return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
def check(row):
    aid, sur, tfrag, year, jfrag = row
    out = []; ok = True
    ins = inspire(aid); time.sleep(0.6); ax = arxiv(aid); time.sleep(3)
    if ins is None and ax is None: return False, "no record in INSPIRE or arXiv"
    if ins:
        t = ins["titles"][0]["title"]; au = [a["full_name"] for a in ins.get("authors", [])]
        pi = ins.get("publication_info", [{}])[0]; jr = f'{pi.get("journal_title","")} {pi.get("journal_volume","")} ({pi.get("year","")}) {pi.get("artid","")}'.strip()
        yr = (ins.get("earliest_date") or ins.get("preprint_date") or "")[:4]
        out.append(f"INSPIRE: {t} | {au[0] if au else ''} | {yr} | {jr} | doi {(ins.get('dois') or [{}])[0].get('value','-')}")
    else: t = au = jr = yr = None
    if ax:
        out.append(f"arXiv: {ax['title']} | {ax['authors'][0]} | {ax['date']} | jref {ax['jref']}")
        t2 = ax["title"]; au2 = ax["authors"]; yr2 = ax["date"][:4]
    else: t2 = au2 = yr2 = None
    titles = [x for x in (t, t2) if x]; auths = [x for x in (au, au2) if x]; yrs = [x for x in (yr, yr2) if x]
    if not any(norm(tfrag) in norm(x) for x in titles): ok = False; out.append("FAIL title")
    if not any(any(norm(sur) in norm(a) for a in al[:3]) for al in auths): ok = False; out.append("FAIL author")
    if year != "-" and year not in yrs: ok = False; out.append("FAIL year")
    if jfrag != "-" and not (ins and norm(jfrag) in norm(jr)) and not (ax and norm(jfrag) in norm(ax["jref"])): ok = False; out.append("FAIL journal")
    return ok, " || ".join(out)
if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        rows = [("hep-th/0502034", "Sorkin", "On Choptuik's scaling in higher dimensions", "2005", "Phys.Rev.D 71"),   # must PASS
                ("gr-qc/0502034", "Sorkin", "On Choptuik's scaling in higher dimensions", "2005", "Phys.Rev.D 71"),   # wrong category: must FAIL
                ("hep-th/0502034", "Sorkin", "On Choptuik's scaling in higher dimensions", "2006", "-")]              # wrong year: must FAIL
        exp = [True, False, False]; bad = 0
        for r, e in zip(rows, exp):
            ok, msg = check(r); print("selftest", r[0], r[3], "->", "PASS" if ok else "FAIL", "(expected", "PASS)" if e else "FAIL)")
            bad += (ok != e)
        print("SELFTEST", "OK" if bad == 0 else "BROKEN"); sys.exit(bad)
    rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
    allok = True
    with open(os.path.expanduser("~/out1215/verified.tsv"), "w") as f:
        for r in rows:
            ok, msg = check(r); allok &= ok
            f.write("\t".join([("PASS" if ok else "FAIL"), r[0], msg]) + "\n"); print("PASS" if ok else "FAIL", r[0], msg[:200])
    sys.exit(0 if allok else 1)
