#!/usr/bin/env python3
"""Are a branch's new numbers quoted in main's documents?

usage: quoted.py REPO MAINREF ANALYSIS.json OUT.json [--only BRANCH ...]

Number tokens: decimals with >= 4 digits after the point (3.14159) and exponent forms (1.5e-12).
Branch side: tokens in lines the branch adds over its merge base in documents it touches
(.md, .tex, .csv, .txt) -- tokens of main's version of the same file are not subtracted.
Main side: every token in main's README.md, findings.csv, named_values.csv, all_values.csv and every
.md/.tex file of the tree (notes/, proof/, matter/, paper/, ...).  A token counts as quoted
if main has a token with the same decimal exponent whose significant digits (trailing zeros dropped)
are a prefix of the branch's or the other way round, at least 5 digits each: main may quote fewer
digits than the branch holds.  Tokens of fewer than 5 digits, integers, arXiv ids and DOI prefixes are skipped.
A hit can be a constant both texts share (a published value), so the count bounds from above how much of the
branch's own result main quotes; lacking_ex lists the branch's numbers main does not have.
"""
import sys, re, json, subprocess, collections
from decimal import Decimal, InvalidOperation

TOK = re.compile(r"(?<![\w.])-?\d+\.\d{4,}(?:[eE][+-]?\d+)?|(?<![\w.])\d(?:\.\d+)?[eE][+-]?\d{2,}")
DOC = (".md", ".tex", ".csv", ".txt")


ARXIV = re.compile(r"^\d{4}\.\d{4,5}$")      # arXiv ids
DOI = re.compile(r"^10\.\d{4,5}$")            # DOI prefixes


def key(t):
    """(decimal exponent, significant digits without trailing zeros), or None if fewer than 5 digits"""
    if ARXIV.match(t) or DOI.match(t):
        return None
    try:
        d = Decimal(t.lstrip("-"))
    except InvalidOperation:
        return None
    if d == 0:
        return None
    sign, digs, exp = d.as_tuple()
    s = "".join(map(str, digs)).rstrip("0")
    s = s.lstrip("0")
    if len(s) < 5:
        return None
    e10 = d.adjusted()
    return e10, s


def git(repo, *a):
    return subprocess.run(["git", "-C", repo, *a], capture_output=True).stdout


def main():
    repo, mainref, ana, out = sys.argv[1:5]
    only = sys.argv[6:] if len(sys.argv) > 5 and sys.argv[5] == "--only" else None
    A = json.load(open(ana))
    ents = git(repo, "ls-tree", "-r", "-z", mainref).decode().split("\0")
    docs = [e.split("\t", 1)[1] for e in ents if e and (e.split("\t", 1)[1].endswith((".md", ".tex"))
            or e.split("\t", 1)[1] in ("findings.csv", "named_values.csv", "all_values.csv"))]
    corpus = {}
    p = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    for d in docs:
        p.stdin.write(f"{mainref}:{d}\n".encode()); p.stdin.flush()
        hdr = p.stdout.readline().split()
        if len(hdr) < 3 or hdr[1] != b"blob":
            continue
        data = p.stdout.read(int(hdr[2])); p.stdout.read(1)
        for t in set(TOK.findall(data.decode("utf-8", "replace"))):
            k = key(t)
            if k:
                corpus.setdefault((k[0], k[1][:5]), []).append((k[1], t, d))
    sys.stderr.write(f"main docs: {len(docs)} files, {len(corpus)} number tokens\n")
    res = {}
    for b, r in A.items():
        if only and b not in only:
            continue
        mb = r["mb"]
        toks = collections.Counter()
        where = {}
        for path, v in r["files"].items():
            if not path.endswith(DOC) or v["kind"] in ("absent_at_tip",):
                continue
            new = git(repo, "show", f"{b}:{path}").decode("utf-8", "replace")
            old = git(repo, "show", f"{mb}:{path}").decode("utf-8", "replace")
            oldlines = collections.Counter(old.splitlines())
            for ln in new.splitlines():
                if oldlines[ln] > 0:
                    oldlines[ln] -= 1
                    continue
                for t in TOK.findall(ln):
                    toks[t] += 1
                    where.setdefault(t, path)
        n = len(toks)
        def hit(t):
            k = key(t)
            if not k:
                return None
            for s2, t2, d2 in corpus.get((k[0], k[1][:5]), ()):
                if s2.startswith(k[1]) or k[1].startswith(s2):
                    return (t2, d2)
            return None
        toks = collections.Counter({t: n for t, n in toks.items() if key(t)})
        n = len(toks)
        hits = {t: hit(t) for t in toks}
        found = [t for t in toks if hits[t]]
        lacking = [t for t in toks if not hits[t]]
        res[b] = dict(n_tokens=len(toks), n_in_main=len(found),
                      found_ex=[(t, hits[t][0], hits[t][1]) for t in sorted(found, key=len, reverse=True)[:4]],
                      lacking_ex=[(t, where[t]) for t in sorted(lacking, key=len, reverse=True)[:6]])
    json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
