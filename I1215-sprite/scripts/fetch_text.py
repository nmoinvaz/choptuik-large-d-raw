"""Download arXiv PDF into src/<id>/ and extract text with pypdf. usage: fetch_text.py <arxiv-id> [version]"""
import sys, os, hashlib, urllib.request, subprocess, datetime
aid = sys.argv[1]; ver = sys.argv[2] if len(sys.argv) > 2 else ""
d = os.path.expanduser("~/out1215/src/" + aid.replace("/", "_")); os.makedirs(d, exist_ok=True)
pdf = d + "/paper.pdf"
if not os.path.exists(pdf):
    req = urllib.request.Request(f"https://arxiv.org/pdf/{aid}{ver}", headers={"User-Agent": "lit-review-1215"})
    open(pdf, "wb").write(urllib.request.urlopen(req, timeout=90).read())
sha = hashlib.sha256(open(pdf, "rb").read()).hexdigest()[:16]
from pypdf import PdfReader
r = PdfReader(pdf)
txt = "\n".join(f"\n=====PAGE {i+1}=====\n" + (p.extract_text() or "") for i, p in enumerate(r.pages))
open(d + "/paper.txt", "w").write(txt)
line = f"{datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M}\t{aid}{ver}\tpages={len(r.pages)}\tchars={len(txt)}\tsha256[:16]={sha}"
open(os.path.expanduser("~/out1215/readlog.tsv"), "a").write(line + "\n"); print(line)
