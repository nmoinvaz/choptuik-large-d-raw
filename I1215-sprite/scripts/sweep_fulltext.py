"""Fetch full text of INSPIRE-harvested papers and grep for convergence statements. usage: sweep_fulltext.py <out.tsv> <regex> <maxn> <harvest1> [harvest2 ...]
Titles filtered by TITLE_RE env (default: all). Skips papers without arXiv id."""
import sys, os, re, json, time, hashlib, urllib.request
out, pat, mx = sys.argv[1], re.compile(sys.argv[2], re.I), int(sys.argv[3]); names = sys.argv[4:]
tre = re.compile(os.environ.get("TITLE_RE", "."), re.I)
from pypdf import PdfReader
ids = {}
for n in names:
    for h in json.load(open(os.path.expanduser(f"~/out1215/src/{n}.json"))):
        m = h["metadata"]; ax = (m.get("arxiv_eprints") or [{}])[0].get("value")
        t = re.sub(r"<[^>]+>", "", m["titles"][0]["title"])
        if ax and tre.search(t): ids.setdefault(ax, t)
ids = dict(list(ids.items())[:mx]); print(len(ids), "papers", flush=True)
rows = []
for ax, t in ids.items():
    d = os.path.expanduser("~/out1215/src/sweep_" + ax.replace("/", "_")); os.makedirs(d, exist_ok=True)
    pdf = d + "/paper.pdf"
    try:
        if not os.path.exists(pdf):
            open(pdf, "wb").write(urllib.request.urlopen(urllib.request.Request(f"https://arxiv.org/pdf/{ax}", headers={"User-Agent": "lit-review-1215"}), timeout=60).read()); time.sleep(2.5)
        r = PdfReader(pdf); txt = "\n".join((p.extract_text() or "") for p in r.pages)
    except Exception as e:
        rows.append((ax, t[:80], "ERROR " + str(e)[:60], "")); print("ERR", ax, e, flush=True); continue
    txt = re.sub(r"\s+", " ", txt); open(d + "/paper.txt", "w").write("=====PAGE 1=====\n" + txt)
    hits = [(m.start(), m.group(0)) for m in pat.finditer(txt)]
    sn = "; ".join(txt[max(0, s - 90):s + 140] for s, _ in hits[:2])
    rows.append((ax, t[:80], f"{len(hits)} hits", sn)); print(ax, len(hits), flush=True)
with open(out, "w") as f:
    f.write("arxiv\ttitle\thits\tfirst_snippets\n")
    for r in rows: f.write("\t".join(r) + "\n")
