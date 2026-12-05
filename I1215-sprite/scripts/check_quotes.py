"""Verbatim-quote checker. usage: check_quotes.py quotes.tsv | --selftest
quotes.tsv: <dir under src/><TAB><quote>. Both sides: NFKC, whitespace collapsed, hyphenation 'x- y' joined, case kept."""
import sys, os, re, unicodedata
def norm(s):
    s = unicodedata.normalize("NFKC", s); s = re.sub("[\u2010-\u2015\u2212]", "-", s); s = re.sub(r"\s+", " ", s); s = re.sub(r"(?<=\w)- (?=[a-z])", "", s); s = s.replace("­", "")
    return re.sub(r"\s+", " ", s).strip()
cache = {}
def text(d):
    if d not in cache:
        t = open(os.path.expanduser(f"~/out1215/src/{d}/paper.txt"), encoding="utf8").read()
        t = re.sub(r"=====PAGE \d+=====", " ", t); cache[d] = norm(t)
    return cache[d]
def found(d, q): return norm(q) in text(d)
if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        q = "We will explain that it is not, but is instead only asymptotic."
        a = found("1502.02820", q); b = found("1502.02820", q.replace("asymptotic", "convergent")); c = found("1810.02314", q)
        print("selftest: true quote ->", a, "| one word changed ->", b, "| right quote, wrong source ->", c)
        ok = a and not b and not c; print("SELFTEST", "OK" if ok else "BROKEN"); sys.exit(0 if ok else 1)
    bad = 0; n = 0
    for l in open(sys.argv[1], encoding="utf8"):
        if not l.strip() or l.startswith("#"): continue
        d, q = l.rstrip("\n").split("\t", 1); n += 1
        ok = found(d, q); bad += (not ok); print("OK  " if ok else "MISS", d, "|", q[:90])
    print(f"{n} quotes, {bad} missing"); sys.exit(1 if bad else 0)
